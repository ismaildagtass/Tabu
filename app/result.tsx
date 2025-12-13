import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { useRouter } from 'expo-router';
import { PartyPopper, Trophy } from 'lucide-react-native';
import React, { useEffect, useRef } from 'react';
import { Animated, StatusBar, StyleSheet, TouchableOpacity, View, useWindowDimensions } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useGame } from '../context/GameContext';

export default function ResultScreen() {
    const router = useRouter();
    const { score, resetGame, settings } = useGame();
    const { width } = useWindowDimensions();

    const scaleAnim = useRef(new Animated.Value(1)).current;
    const fadeAnim = useRef(new Animated.Value(0)).current;

    // Calculate Outcome
    const sortedTeams = [...(settings.teams || [])].sort((a, b) => (score[b.id] || 0) - (score[a.id] || 0));
    const winnerScore = score[sortedTeams[0]?.id] || 0;
    const winners = sortedTeams.filter(t => (score[t.id] || 0) === winnerScore);
    const isDraw = winners.length === settings.teams?.length && winners.length > 1; // All teams tied

    // Determine Winner Display
    const winnerName = isDraw ? 'DOSTLUK' : winners.map(w => w.name).join(' & ');
    const winnerColor = isDraw ? '#FFD700' : winners[0].color; // Use first winner's color or gold for draw

    const handleRestart = () => {
        resetGame();
        router.replace('/game');
    };

    const handleHome = () => {
        resetGame();
        router.replace('/');
    }

    useEffect(() => {
        // Pulse animation for trophy
        Animated.loop(
            Animated.sequence([
                Animated.timing(scaleAnim, {
                    toValue: 1.1,
                    duration: 1000,
                    useNativeDriver: true,
                }),
                Animated.timing(scaleAnim, {
                    toValue: 1,
                    duration: 1000,
                    useNativeDriver: true,
                }),
            ])
        ).start();

        // Fade in content
        Animated.timing(fadeAnim, {
            toValue: 1,
            duration: 800,
            useNativeDriver: true,
        }).start();
    }, [scaleAnim, fadeAnim]);

    return (
        <ThemedView style={styles.container}>
            <StatusBar barStyle="light-content" />
            <SafeAreaView style={styles.safeArea}>
                <Animated.View style={[styles.content, { opacity: fadeAnim }]}>

                    {/* Winner Section */}
                    <View style={styles.winnerSection}>
                        <Animated.View style={{ transform: [{ scale: scaleAnim }] }}>
                            <Trophy color={winnerColor} size={width * 0.3} />
                        </Animated.View>
                        {/* Party Poppers */}
                        {!isDraw && (
                            <View style={styles.partyContainer}>
                                <PartyPopper color={winnerColor} size={40} style={{ transform: [{ rotate: '-30deg' }] }} />
                                <PartyPopper color={winnerColor} size={40} style={{ transform: [{ rotate: '30deg' }] }} />
                            </View>
                        )}

                        <ThemedText style={[styles.winnerText, { color: winnerColor }]}>
                            {winnerName.toUpperCase()}
                        </ThemedText>
                        {!isDraw && <ThemedText style={styles.winLabel}>KAZANDI!</ThemedText>}
                    </View>

                    {/* Score Board */}
                    <View style={styles.scoreBoard}>
                        {sortedTeams.map((team, index) => (
                            <View key={team.id} style={styles.teamScoreRow}>
                                <View style={styles.rankBadge}>
                                    <ThemedText style={styles.rankText}>{index + 1}</ThemedText>
                                </View>
                                <View style={styles.teamInfo}>
                                    <ThemedText style={[styles.teamNameScore, { color: team.color }]}>{team.name}</ThemedText>
                                </View>
                                <ThemedText style={styles.scoreValue}>{score[team.id] || 0}</ThemedText>
                            </View>
                        ))}
                    </View>

                    {/* Buttons */}
                    <View style={styles.buttonContainer}>
                        <TouchableOpacity style={styles.restartButton} onPress={handleRestart} activeOpacity={0.8}>
                            <ThemedText style={styles.restartButtonText}>TEKRAR OYNA</ThemedText>
                        </TouchableOpacity>

                        <TouchableOpacity style={styles.homeButton} onPress={handleHome} activeOpacity={0.8}>
                            <ThemedText style={styles.homeButtonText}>ANA MENÜ</ThemedText>
                        </TouchableOpacity>
                    </View>

                </Animated.View>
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
    },
    content: {
        flex: 1,
        justifyContent: 'space-between',
        alignItems: 'center',
        paddingVertical: 40,
        paddingHorizontal: 20,
    },
    winnerSection: {
        alignItems: 'center',
        marginTop: 20,
    },
    partyContainer: {
        flexDirection: 'row',
        gap: 120,
        marginTop: -40,
        marginBottom: 20,
    },
    winnerText: {
        fontSize: 42,
        lineHeight: 50,
        fontWeight: '900',
        textAlign: 'center',
        marginTop: 20,
        textShadowColor: 'rgba(0,0,0,0.5)',
        textShadowOffset: { width: 0, height: 4 },
        textShadowRadius: 10,
        includeFontPadding: false,
        textAlignVertical: 'center',
    },
    winLabel: {
        fontSize: 24,
        color: '#fff',
        fontWeight: '600',
        letterSpacing: 4,
        marginTop: 5,
        opacity: 0.8,
    },
    scoreBoard: {
        width: '100%',
        paddingHorizontal: 20,
        gap: 15,
    },
    teamScoreRow: {
        flexDirection: 'row',
        alignItems: 'center',
        backgroundColor: 'rgba(255,255,255,0.05)',
        padding: 15,
        borderRadius: 20,
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
        justifyContent: 'space-between',
    },
    rankBadge: {
        width: 30,
        height: 30,
        borderRadius: 15,
        backgroundColor: 'rgba(255,255,255,0.1)',
        justifyContent: 'center',
        alignItems: 'center',
        marginRight: 15,
    },
    rankText: {
        color: '#aaa',
        fontWeight: 'bold',
        fontSize: 14,
    },
    teamInfo: {
        flex: 1,
    },
    teamNameScore: {
        fontSize: 18,
        fontWeight: 'bold',
        color: '#fff',
    },
    scoreValue: {
        fontSize: 32,
        lineHeight: 40, // Fix clipping
        fontWeight: '900',
        color: '#fff',
        marginLeft: 15,
        minWidth: 60,
        textAlign: 'center', // Center alignment as requested
        includeFontPadding: false, // Ensure consistent vertical rendering
        paddingVertical: 0,
    },
    buttonContainer: {
        width: '100%',
        gap: 15,
        marginBottom: 20,
    },
    restartButton: {
        backgroundColor: '#007AFF',
        paddingVertical: 20,
        borderRadius: 20,
        alignItems: 'center',
        elevation: 5,
        shadowColor: '#007AFF',
        shadowOffset: { width: 0, height: 4 },
        shadowOpacity: 0.3,
        shadowRadius: 8,
    },
    restartButtonText: {
        color: '#fff',
        fontSize: 20,
        fontWeight: 'bold',
        letterSpacing: 1,
    },
    homeButton: {
        backgroundColor: 'rgba(255,255,255,0.1)',
        paddingVertical: 20,
        borderRadius: 20,
        alignItems: 'center',
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
    },
    homeButtonText: {
        color: '#aaa',
        fontSize: 18,
        fontWeight: '600',
    },
});
