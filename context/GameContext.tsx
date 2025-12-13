import React, { createContext, ReactNode, useContext, useEffect, useState } from 'react';
import wordsData from '../assets/data/words.json';

export interface Card {
    id: string;
    word: string;
    forbidden: string[];
    category: string;
    difficulty: 'easy' | 'medium' | 'hard';
}

export interface Score {
    [teamId: string]: number;
}

export interface Settings {
    roundTime: number;
    winScore: number;
    category: string;
    difficulty: 'easy' | 'medium' | 'hard' | 'mixed';
    teams: TeamConfig[];
    passLimit: number;
}

export interface TeamConfig {
    id: string;
    name: string;
    color: string;
}

export type GameState = 'idle' | 'ready' | 'countdown' | 'playing' | 'paused' | 'finished' | 'intermission';

export type Team = string;

interface GameContextType {
    gameState: GameState;
    setGameState: (state: GameState) => void;
    score: Score;
    currentTeam: Team;
    timeLeft: number;
    passCount: number;
    currentCard: Card | null;
    startGame: () => void;
    handleCorrect: () => void;
    handleTaboo: () => void;
    handlePass: () => void;
    pauseGame: () => void;
    resumeGame: () => void;
    resetGame: () => void;
    startNextRound: () => void;
    roundScore: number;
    settings: Settings;
    setSettings: (settings: Settings) => void;
}

const GameContext = createContext<GameContextType | undefined>(undefined);

export const useGame = () => {
    const context = useContext(GameContext);
    if (!context) {
        throw new Error('useGame must be used within a GameProvider');
    }
    return context;
};

interface GameProviderProps {
    children: ReactNode;
}

export const GameProvider: React.FC<GameProviderProps> = ({ children }) => {
    const [gameState, setGameState] = useState<GameState>('idle');
    const [score, setScore] = useState<Score>({});
    const [roundScore, setRoundScore] = useState<number>(0);
    const [currentTeam, setCurrentTeam] = useState<Team>('1');
    const [timeLeft, setTimeLeft] = useState<number>(60);
    const [passCount, setPassCount] = useState<number>(0);
    const [currentCard, setCurrentCard] = useState<Card | null>(null);
    const [deck, setDeck] = useState<Card[]>([]);
    const [playedWordIds, setPlayedWordIds] = useState<string[]>([]);
    const [settings, setSettings] = useState<Settings>({
        roundTime: 60,
        winScore: 50,
        category: 'mix',
        difficulty: 'mixed',
        teams: [
            { id: '1', name: 'A TAKIMI', color: '#FF4B4B' },
            { id: '2', name: 'B TAKIMI', color: '#4CAF50' },
        ],
        passLimit: 5,
    });

    // Shuffle array
    const shuffle = (array: any[]) => {
        let currentIndex = array.length, randomIndex;
        while (currentIndex != 0) {
            randomIndex = Math.floor(Math.random() * currentIndex);
            currentIndex--;
            [array[currentIndex], array[randomIndex]] = [
                array[randomIndex], array[currentIndex]];
        }
        return array;
    };

    const startGame = () => {
        let filteredWords = [...wordsData] as Card[];

        // Filter by Category
        if (settings.category !== 'mix') {
            filteredWords = filteredWords.filter(word => word.category === settings.category);
        }

        // Filter by Difficulty
        if (settings.difficulty !== 'mixed') {
            filteredWords = filteredWords.filter(word => word.difficulty === settings.difficulty);
        }

        // Filter out played words
        let availableWords = filteredWords.filter(word => !playedWordIds.includes(word.id));

        // If we ran out of words, reset played history for this specific subset
        if (availableWords.length === 0) {
            // Find ids that belong to the current filter
            const currentFilterIds = filteredWords.map(w => w.id);
            // Remove them from played history
            setPlayedWordIds(prev => prev.filter(id => !currentFilterIds.includes(id)));
            availableWords = filteredWords;
        }

        const shuffledDeck = shuffle(availableWords);
        setDeck(shuffledDeck);
        setCurrentCard(shuffledDeck[0]);
        const initialScores: Score = {};
        settings.teams.forEach(t => initialScores[t.id] = 0);
        setScore(initialScores);
        setRoundScore(0);
        setCurrentTeam(settings.teams[0].id);
        setTimeLeft(settings.roundTime);
        setPassCount(0);
        setGameState('countdown');
    };

    const nextCard = () => {
        if (currentCard) {
            setPlayedWordIds(prev => [...prev, currentCard.id]);
        }

        const currentIndex = deck.findIndex(card => card.id === currentCard?.id);
        if (currentIndex < deck.length - 1) {
            setCurrentCard(deck[currentIndex + 1]);
        } else {
            // End of deck for this round, maybe shuffle or end round?
            // For now, let's just loop or stop. Ideally, deck should be large enough.
            // If deck finishes mid-game, we should probably reshuffle remaining available words.
            // But since we load a fresh deck each game, this handles "next card in current game".
            // If we run out of cards IN A GAME, that's rare with 200 words.
            // Let's just wrap around for safety but in reality we want more words.
            setCurrentCard(deck[0]);
        }
    };

    const handleCorrect = () => {
        setScore(prev => {
            const newScore = (prev[currentTeam] || 0) + 1;
            if (newScore >= settings.winScore) {
                setGameState('finished');
            }
            return {
                ...prev,
                [currentTeam]: newScore
            };
        });
        setRoundScore(prev => prev + 1);
        if ((score[currentTeam] || 0) + 1 < settings.winScore) {
            nextCard();
        }
    };

    const handleTaboo = () => {
        setScore(prev => ({
            ...prev,
            [currentTeam]: (prev[currentTeam] || 0) - 1
        }));
        setRoundScore(prev => prev - 1);
        nextCard();
    };

    const handlePass = () => {
        if (passCount >= settings.passLimit) return;
        setPassCount(prev => prev + 1);
        nextCard();
    };

    const switchTeam = () => {
        const currentParamsIndex = settings.teams.findIndex(t => t.id === currentTeam);
        const nextIndex = (currentParamsIndex + 1) % settings.teams.length;
        setCurrentTeam(settings.teams[nextIndex].id);
        setTimeLeft(settings.roundTime);
        setPassCount(0);
        setGameState('intermission');
    };

    const startNextRound = () => {
        setRoundScore(0);
        nextCard(); // Ensure new card for next team
        setGameState('countdown');
    };

    const pauseGame = () => {
        setGameState('paused');
    };

    const resumeGame = () => {
        setGameState('countdown');
    };

    const resetGame = () => {
        setGameState('idle');
        setScore({});
        setCurrentTeam(settings.teams[0]?.id || '1');
        setTimeLeft(settings.roundTime);
        setCurrentCard(null);
        setDeck([]);
    };

    useEffect(() => {
        let timer: any;
        if (gameState === 'playing' && timeLeft > 0) {
            timer = setInterval(() => {
                setTimeLeft((prev) => prev - 1);
            }, 1000);
        } else if (timeLeft === 0 && gameState === 'playing') {
            // Round over
            switchTeam();
        }
        return () => clearInterval(timer);
    }, [gameState, timeLeft]);

    return (
        <GameContext.Provider value={{
            gameState,
            setGameState,
            score,
            currentTeam,
            timeLeft,
            passCount,
            currentCard,
            startGame,
            handleCorrect,
            handleTaboo,
            handlePass,
            pauseGame,
            resumeGame,
            resetGame,
            startNextRound,
            roundScore,
            settings,
            setSettings
        }}>
            {children}
        </GameContext.Provider>
    );
};
