import { Card } from '@/components/Card';
import { GameControls } from '@/components/GameControls';
import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { useRouter } from 'expo-router';
import { Home, Play } from 'lucide-react-native';
import React, { useEffect, useRef, useState } from 'react';
import { Animated, Easing, StatusBar, StyleSheet, TouchableOpacity, View, useWindowDimensions } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useGame } from '../context/GameContext';


export default function GameScreen() {
    const router = useRouter();
    const {
        currentCard,
        timeLeft,
        score,
        currentTeam,
        handleCorrect,
        handleTaboo,
        handlePass,
        passCount,
        gameState,
        resumeGame,
        setGameState,
        pauseGame,
        startNextRound,
        roundScore,
        settings
    } = useGame();

    const currentTeamConfig = settings.teams?.find(t => t.id === currentTeam) || settings.teams?.[0];
    const { width, height } = useWindowDimensions();
    const circleSize = Math.min(width, height) * 0.6;
    const timerSize = width * 0.18; // Responsive timer size

    const [countdown, setCountdown] = useState(3);

    // Animations
    const fadeAnim = useRef(new Animated.Value(0)).current;
    const scaleAnim = useRef(new Animated.Value(0.9)).current;
    const timerPulseAnim = useRef(new Animated.Value(1)).current;
    const countdownScaleAnim = useRef(new Animated.Value(0.5)).current;
    const countdownOpacityAnim = useRef(new Animated.Value(0)).current;

    useEffect(() => {
        if (gameState === 'finished') {
            router.replace('/result');
        }
    }, [gameState, router]);

    // Card Transition Animation
    useEffect(() => {
        if (currentCard) {
            fadeAnim.setValue(0);
            scaleAnim.setValue(0.95);
            Animated.parallel([
                Animated.timing(fadeAnim, {
                    toValue: 1,
                    duration: 300,
                    useNativeDriver: true,
                    easing: Easing.out(Easing.cubic),
                }),
                Animated.spring(scaleAnim, {
                    toValue: 1,
                    friction: 8,
                    tension: 40,
                    useNativeDriver: true,
                }),
            ]).start();
        }
    }, [currentCard, fadeAnim, scaleAnim]);

    // Timer Warning Pulse
    useEffect(() => {
        if (timeLeft <= 10 && gameState === 'playing') {
            Animated.loop(
                Animated.sequence([
                    Animated.timing(timerPulseAnim, {
                        toValue: 1.2,
                        duration: 500,
                        useNativeDriver: true,
                    }),
                    Animated.timing(timerPulseAnim, {
                        toValue: 1,
                        duration: 500,
                        useNativeDriver: true,
                    }),
                ])
            ).start();
        } else {
            timerPulseAnim.setValue(1);
        }
    }, [timeLeft, gameState, timerPulseAnim]);

    // Reset countdown when ready or idle
    useEffect(() => {
        if (gameState === 'ready' || gameState === 'idle') {
            setCountdown(3);
        }
    }, [gameState]);

    useEffect(() => {
        let timer: any;
        if (gameState === 'countdown') {
            timer = setInterval(() => {
                setCountdown((prev) => {
                    if (prev <= 1) {
                        clearInterval(timer);
                        return 0;
                    }
                    return prev - 1;
                });
            }, 1000);
        }
        return () => clearInterval(timer);
    }, [gameState]);

    // Countdown Animation Trigger
    useEffect(() => {
        if (gameState === 'countdown' && countdown > 0) {
            countdownScaleAnim.setValue(0.5);
            countdownOpacityAnim.setValue(0);

            Animated.parallel([
                Animated.spring(countdownScaleAnim, {
                    toValue: 1,
                    friction: 6,
                    tension: 80,
                    useNativeDriver: true,
                }),
                Animated.timing(countdownOpacityAnim, {
                    toValue: 1,
                    duration: 200,
                    useNativeDriver: true,
                })
            ]).start();
        }
    }, [countdown, gameState, countdownOpacityAnim, countdownScaleAnim]);

    // Trigger Game Start
    useEffect(() => {
        if (countdown === 0 && gameState === 'countdown') {
            setGameState('playing');
        }
    }, [countdown, gameState, setGameState]);

    // Handle Quit Game
    const handleQuit = () => {
        setGameState('idle');
        router.replace('/');
    };

    if (gameState === 'paused') {
        return (
            <ThemedView style={styles.container}>
                <StatusBar barStyle="light-content" />
                <SafeAreaView style={[styles.container, styles.centerContent]}>
                    <View style={styles.readyCard}>
                        <ThemedText type="title" style={styles.readyTitle}>OYUN DURAKLATILDI</ThemedText>

                        <View style={styles.divider} />

                        <TouchableOpacity style={styles.readyButton} onPress={resumeGame} activeOpacity={0.8}>
                            <Play color="#fff" size={24} style={{ marginRight: 10 }} />
                            <ThemedText style={styles.readyButtonText}>DEVAM ET</ThemedText>
                        </TouchableOpacity>

                        <TouchableOpacity
                            style={[styles.readyButton, styles.quitButton]}
                            onPress={handleQuit}
                            activeOpacity={0.8}
                        >
                            <Home color="#fff" size={24} style={{ marginRight: 10 }} />
                            <ThemedText style={styles.readyButtonText}>ANA MENÜ</ThemedText>
                        </TouchableOpacity>
                    </View>
                </SafeAreaView>
            </ThemedView>
        );
    }

    if (gameState === 'ready') {
        return (
            <ThemedView style={styles.container}>
                <StatusBar barStyle="light-content" />
                <SafeAreaView style={[styles.container, styles.centerContent]}>
                    <View style={styles.readyCard}>
                        <ThemedText type="title" style={styles.readyTitle}>İLK TUR</ThemedText>
                        <ThemedText style={[styles.teamName, { color: currentTeamConfig?.color }]}>
                            {currentTeamConfig?.name}
                        </ThemedText>
                        <View style={styles.divider} />
                        <TouchableOpacity style={styles.readyButton} onPress={resumeGame} activeOpacity={0.8}>
                            <ThemedText style={styles.readyButtonText}>BAŞLA</ThemedText>
                        </TouchableOpacity>
                    </View>
                </SafeAreaView>
            </ThemedView>
        );
    }

    if (gameState === 'intermission') {
        return (
            <ThemedView style={styles.container}>
                <StatusBar barStyle="light-content" />
                <SafeAreaView style={[styles.container, styles.centerContent]}>
                    <View style={styles.readyCard}>
                        <ThemedText type="title" style={[styles.readyTitle, { color: '#FFD700', fontSize: 32 }]}>SÜRE DOLDU!</ThemedText>

                        <View style={styles.roundScoreContainer}>
                            <ThemedText style={styles.roundScoreLabel}>BU TUR KAZANILAN PUAN</ThemedText>
                            <ThemedText style={styles.roundScoreValue}>{roundScore}</ThemedText>
                        </View>

                        <View style={styles.divider} />

                        <ThemedText style={styles.readyTitle}>SIRADAKİ</ThemedText>
                        <ThemedText style={styles.readyTitle}>SIRADAKİ</ThemedText>
                        <ThemedText style={[styles.teamName, { color: currentTeamConfig?.color }]}>
                            {currentTeamConfig?.name}
                        </ThemedText>

                        <TouchableOpacity style={styles.readyButton} onPress={startNextRound} activeOpacity={0.8}>
                            <ThemedText style={styles.readyButtonText}>TURU BAŞLAT</ThemedText>
                        </TouchableOpacity>
                    </View>
                </SafeAreaView>
            </ThemedView>
        );
    }

    if (gameState === 'countdown') {
        return (
            <ThemedView style={styles.container}>
                <StatusBar barStyle="light-content" />
                <SafeAreaView style={[styles.container, styles.centerContent]}>
                    <View style={[styles.countdownCircle, { width: circleSize, height: circleSize, borderRadius: circleSize / 2 }]}>
                        <Animated.Text style={[
                            styles.countdownText,
                            {
                                fontSize: circleSize * 0.5,
                                opacity: countdownOpacityAnim,
                                transform: [{ scale: countdownScaleAnim }]
                            }
                        ]}>
                            {countdown}
                        </Animated.Text>
                    </View>
                </SafeAreaView>
            </ThemedView>
        );
    }

    if (!currentCard) return null;

    return (
        <ThemedView style={styles.container}>
            <StatusBar barStyle="light-content" />
            <SafeAreaView style={styles.safeArea}>
                {/* Header / HUD */}
                <View style={styles.header}>
                    <View style={styles.scoresContainer}>
                        {settings.teams?.map((team) => (
                            <View
                                key={team.id}
                                style={[
                                    styles.scorePill,
                                    currentTeam === team.id && styles.activeScorePill,
                                    currentTeam === team.id && { borderColor: team.color, backgroundColor: 'rgba(255,255,255,0.1)' }
                                ]}
                            >
                                <ThemedText style={[styles.scoreLabel, currentTeam === team.id && { color: team.color }]}>
                                    {team.name}
                                </ThemedText>
                                <ThemedText style={styles.scoreValue}>{score[team.id] || 0}</ThemedText>
                            </View>
                        ))}
                    </View>

                    {/* Timer Centered below or above? Let's float it absolutely or put it between scores if 2 teams, but for N teams maybe separate row */}
                    {/* For better UX with N teams, let's put Timer in the center of the screen top, over the scores? No, that blocks.
                        Let's put Timer below scores? 
                    */}
                </View>

                {/* Timer as a floating element or distinct row */}
                <View style={styles.timerRow}>
                    <TouchableOpacity onPress={pauseGame} activeOpacity={0.8}>
                        <Animated.View style={[
                            styles.timerContainer,
                            timeLeft <= 10 && styles.timerWarningContainer,
                            {
                                width: timerSize,
                                height: timerSize,
                                borderRadius: timerSize / 2,
                                transform: [{ scale: timerPulseAnim }]
                            }
                        ]}>
                            <ThemedText style={[
                                styles.timerText,
                                timeLeft <= 10 && styles.timerWarningText,
                                {
                                    fontSize: timerSize * 0.45,
                                    lineHeight: timerSize * 0.45 * 1.2,
                                }
                            ]}>
                                {timeLeft}
                            </ThemedText>
                        </Animated.View>
                    </TouchableOpacity>
                </View>

                {/* Card Area */}
                <View style={styles.cardContainer}>
                    <Animated.View style={{
                        width: '100%',
                        alignItems: 'center',
                        opacity: fadeAnim,
                        transform: [{ scale: scaleAnim }]
                    }}>
                        <Card card={currentCard} />
                    </Animated.View>
                </View>

                {/* Controls */}
                <View style={styles.controlsContainer}>
                    <GameControls
                        onCorrect={handleCorrect}
                        onTaboo={handleTaboo}
                        onPass={handlePass}
                        passCount={passCount}
                        maxPass={settings.passLimit}
                    />
                </View>
            </SafeAreaView>
        </ThemedView>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#0f0f1a',
    },
    safeArea: {
        flex: 1,
        justifyContent: 'space-between',
    },
    centerContent: {
        justifyContent: 'center',
        alignItems: 'center',
        padding: 20,
    },
    header: {
        width: '100%',
        paddingTop: 10,
        flexDirection: 'row',
        alignItems: 'flex-start',
        justifyContent: 'space-between',
        paddingRight: 10,
    },
    scoresContainer: {
        flex: 1,
        flexDirection: 'row',
        justifyContent: 'space-around',
        flexWrap: 'wrap',
        gap: 10,
        paddingHorizontal: 10,
    },
    pauseButton: {
        padding: 10,
        backgroundColor: 'rgba(255,255,255,0.1)',
        borderRadius: 12,
        marginTop: 5,
    },
    timerRow: {
        width: '100%',
        alignItems: 'center',
        marginVertical: 10,
        zIndex: 10,
    },
    scorePill: {
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        backgroundColor: 'rgba(255,255,255,0.08)',
        paddingVertical: 8,
        borderRadius: 16,
        minWidth: 70,
        paddingHorizontal: 12,
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
    },
    activeScorePill: {
        borderWidth: 2,
        shadowColor: '#fff',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.4,
        shadowRadius: 8,
    },
    scoreLabel: {
        fontSize: 10,
        fontWeight: '700',
        color: 'rgba(255,255,255,0.6)',
        marginBottom: 2,
        letterSpacing: 0.5,
    },
    scoreValue: {
        fontSize: 24,
        fontWeight: '800',
        color: '#fff',
    },
    timerContainer: {
        backgroundColor: '#1a1a2e',
        justifyContent: 'center',
        alignItems: 'center',
        borderWidth: 4,
        borderColor: '#007AFF',
        shadowColor: '#007AFF',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.5,
        shadowRadius: 10,
        elevation: 10,
    },
    timerWarningContainer: {
        borderColor: '#FF3B30',
        shadowColor: '#FF3B30',
    },
    timerText: {
        fontWeight: '900',
        color: '#fff',
        includeFontPadding: false,
        textAlign: 'center',
        textAlignVertical: 'center',
    },
    timerWarningText: {
        color: '#FF3B30',
    },
    cardContainer: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
        paddingHorizontal: 20,
        paddingVertical: 10,
    },
    controlsContainer: {
        paddingBottom: 20,
    },
    readyCard: {
        backgroundColor: '#1a1a2e',
        width: '100%',
        padding: 40,
        borderRadius: 30,
        alignItems: 'center',
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
        shadowColor: '#000',
        shadowOffset: { width: 0, height: 10 },
        shadowOpacity: 0.5,
        shadowRadius: 20,
    },
    readyTitle: {
        fontSize: 24,
        lineHeight: 30,
        color: '#aaa',
        marginBottom: 10,
        letterSpacing: 2,
        includeFontPadding: false,
        textAlignVertical: 'center',
    },
    teamName: {
        fontSize: 42,
        lineHeight: 50,
        fontWeight: '900',
        marginBottom: 30,
        textAlign: 'center',
        textAlignVertical: 'center',
        includeFontPadding: false,
        textShadowColor: 'rgba(0,0,0,0.5)',
        textShadowOffset: { width: 0, height: 2 },
        textShadowRadius: 4,
    },
    divider: {
        width: '100%',
        height: 1,
        backgroundColor: 'rgba(255,255,255,0.1)',
        marginBottom: 30,
    },
    readyButton: {
        backgroundColor: '#007AFF',
        paddingHorizontal: 60,
        paddingVertical: 20,
        borderRadius: 40,
        elevation: 5,
        shadowColor: '#007AFF',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.6,
        shadowRadius: 20,
        borderWidth: 1,
        borderColor: '#fff',
        flexDirection: 'row',
        alignItems: 'center',
        justifyContent: 'center',
    },
    quitButton: {
        backgroundColor: 'rgba(255,59,48,0.8)',
        borderColor: '#FF3B30',
        marginTop: 20,
    },
    readyButtonText: {
        fontSize: 24,
        fontWeight: 'bold',
        color: '#fff',
        letterSpacing: 1,
    },
    countdownCircle: {
        backgroundColor: 'rgba(255,255,255,0.05)',
        justifyContent: 'center',
        alignItems: 'center',
        borderWidth: 4,
        borderColor: '#007AFF',
        shadowColor: '#007AFF',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.8,
        shadowRadius: 40,
        elevation: 20,
    },
    countdownText: {
        fontWeight: '900',
        color: '#fff',
        textShadowColor: 'rgba(0, 122, 255, 0.8)',
        textShadowOffset: { width: 0, height: 0 },
        textShadowRadius: 20,
        textAlign: 'center',
        includeFontPadding: false,
    },
    roundScoreContainer: {
        alignItems: 'center',
        marginBottom: 20,
        backgroundColor: 'rgba(255,255,255,0.05)',
        padding: 15,
        borderRadius: 16,
        width: '100%',
    },
    roundScoreLabel: {
        fontSize: 14,
        color: '#aaa',
        marginBottom: 5,
        letterSpacing: 1,
    },
    roundScoreValue: {
        fontSize: 64,
        lineHeight: 76,
        fontWeight: '900',
        color: '#fff',
        includeFontPadding: false,
        textAlign: 'center',
        textAlignVertical: 'center',
        textShadowColor: 'rgba(0,0,0,0.5)',
        textShadowOffset: { width: 0, height: 4 },
        textShadowRadius: 10,
    },
});
