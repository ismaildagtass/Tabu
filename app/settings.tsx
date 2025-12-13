import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { useRouter } from 'expo-router';
import { ArrowLeft, BarChart3, Clock, Pencil, SkipForward, Trophy, Users } from 'lucide-react-native';
import React from 'react';
import { ScrollView, StatusBar, StyleSheet, TextInput, TouchableOpacity, View, useWindowDimensions } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useGame } from '../context/GameContext';

const DIFFICULTIES = [
    { id: 'mixed', label: 'Karışık', color: '#FFD700' },
    { id: 'easy', label: 'Kolay', color: '#4CAF50' },
    { id: 'medium', label: 'Orta', color: '#2196F3' },
    { id: 'hard', label: 'Zor', color: '#FF4B4B' },
];

const TEAM_COLORS = ['#FF4B4B', '#4CAF50', '#2196F3', '#FFD700'];

export default function SettingsScreen() {
    const router = useRouter();
    const { settings, setSettings } = useGame();
    const { width } = useWindowDimensions();

    // Responsive sizes
    const valueFontSize = width * 0.1; // 10% of screen width
    const adjustButtonSize = width * 0.12;
    const adjustTextSize = width * 0.08;

    const updateRoundTime = (increment: boolean) => {
        const newValue = increment ? settings.roundTime + 10 : settings.roundTime - 10;
        if (newValue >= 10) {
            setSettings({ ...settings, roundTime: newValue });
        }
    };

    const updateWinScore = (increment: boolean) => {
        const newValue = increment ? settings.winScore + 10 : settings.winScore - 10;
        if (newValue >= 10) {
            setSettings({ ...settings, winScore: newValue });
        }
    };

    const updatePassLimit = (increment: boolean) => {
        const newValue = increment ? settings.passLimit + 1 : settings.passLimit - 1;
        if (newValue >= 0) {
            setSettings({ ...settings, passLimit: newValue });
        }
    };

    const setDifficulty = (diff: 'easy' | 'medium' | 'hard' | 'mixed') => {
        setSettings({ ...settings, difficulty: diff });
    };

    const updateTeamCount = (count: number) => {
        const currentTeams = settings.teams || [];
        let newTeams = [...currentTeams];
        if (count > newTeams.length) {
            for (let i = newTeams.length; i < count; i++) {
                newTeams.push({
                    id: (i + 1).toString(),
                    name: `${i + 1}. TAKIM`,
                    color: TEAM_COLORS[i % TEAM_COLORS.length]
                });
            }
        } else if (count < newTeams.length) {
            newTeams = newTeams.slice(0, count);
        }
        setSettings({ ...settings, teams: newTeams });
    };

    const updateTeamName = (id: string, text: string) => {
        const newTeams = settings.teams.map(t => t.id === id ? { ...t, name: text } : t);
        setSettings({ ...settings, teams: newTeams });
    };

    return (
        <ThemedView style={styles.container}>
            <StatusBar barStyle="light-content" />
            <SafeAreaView style={styles.safeArea}>
                <View style={styles.header}>
                    <TouchableOpacity onPress={() => router.back()} style={styles.backButton}>
                        <ArrowLeft color="#fff" size={28} />
                    </TouchableOpacity>
                    <ThemedText type="title" style={styles.title}>AYARLAR</ThemedText>
                    <View style={{ width: 28 }} />
                </View>

                <ScrollView contentContainerStyle={styles.content}>
                    {/* Teams Configuration */}
                    <View style={styles.settingCard}>
                        <View style={styles.cardHeader}>
                            <Users color="#00f" size={24} />
                            <ThemedText style={styles.label}>Takımlar</ThemedText>
                        </View>

                        {/* Team Count Selector */}
                        <View style={styles.teamCountContainer}>
                            {[2, 3, 4].map((count) => (
                                <TouchableOpacity
                                    key={count}
                                    style={[
                                        styles.countButton,
                                        settings.teams?.length === count && styles.activeCountButton
                                    ]}
                                    onPress={() => updateTeamCount(count)}
                                >
                                    <ThemedText style={[
                                        styles.countText,
                                        settings.teams?.length === count && styles.activeCountText
                                    ]}>{count}</ThemedText>
                                </TouchableOpacity>
                            ))}
                        </View>

                        {/* Team Names Inputs */}
                        <View style={styles.teamList}>
                            {settings.teams?.map((team) => (
                                <View key={team.id} style={styles.teamInputRow}>
                                    <View style={[styles.teamDot, { backgroundColor: team.color }]} />
                                    <TextInput
                                        style={styles.teamInput}
                                        value={team.name}
                                        onChangeText={(text) => updateTeamName(team.id, text)}
                                        placeholder="Takım İsmi"
                                        placeholderTextColor="#666"
                                    />
                                    <Pencil size={16} color="#666" style={{ marginLeft: 10 }} />
                                </View>
                            ))}
                        </View>
                    </View>

                    {/* Round Time */}
                    <View style={styles.settingCard}>
                        <View style={styles.cardHeader}>
                            <Clock color="#00f" size={24} />
                            <ThemedText style={styles.label}>Tur Süresi</ThemedText>
                        </View>
                        <View style={styles.inputContainer}>
                            <TouchableOpacity
                                style={[
                                    styles.adjustButton,
                                    settings.roundTime <= 10 && styles.disabledButton,
                                    { width: adjustButtonSize, height: adjustButtonSize, borderRadius: adjustButtonSize / 2 }
                                ]}
                                onPress={() => updateRoundTime(false)}
                                disabled={settings.roundTime <= 10}
                            >
                                <ThemedText style={[styles.adjustText, { fontSize: adjustTextSize, lineHeight: adjustTextSize + 4 }]}>-</ThemedText>
                            </TouchableOpacity>
                            <View style={styles.valueContainer}>
                                <ThemedText style={[styles.value, { fontSize: valueFontSize, lineHeight: valueFontSize * 1.2 }]}>{settings.roundTime}</ThemedText>
                                <ThemedText style={styles.unit}>saniye</ThemedText>
                            </View>
                            <TouchableOpacity
                                style={[
                                    styles.adjustButton,
                                    { width: adjustButtonSize, height: adjustButtonSize, borderRadius: adjustButtonSize / 2 }
                                ]}
                                onPress={() => updateRoundTime(true)}
                            >
                                <ThemedText style={[styles.adjustText, { fontSize: adjustTextSize, lineHeight: adjustTextSize + 4 }]}>+</ThemedText>
                            </TouchableOpacity>
                        </View>
                    </View>

                    {/* Win Score */}
                    <View style={styles.settingCard}>
                        <View style={styles.cardHeader}>
                            <Trophy color="#00f" size={24} />
                            <ThemedText style={styles.label}>Kazanma Puanı</ThemedText>
                        </View>
                        <View style={styles.inputContainer}>
                            <TouchableOpacity
                                style={[
                                    styles.adjustButton,
                                    settings.winScore <= 10 && styles.disabledButton,
                                    { width: adjustButtonSize, height: adjustButtonSize, borderRadius: adjustButtonSize / 2 }
                                ]}
                                onPress={() => updateWinScore(false)}
                                disabled={settings.winScore <= 10}
                            >
                                <ThemedText style={[styles.adjustText, { fontSize: adjustTextSize, lineHeight: adjustTextSize + 4 }]}>-</ThemedText>
                            </TouchableOpacity>
                            <View style={styles.valueContainer}>
                                <ThemedText style={[styles.value, { fontSize: valueFontSize, lineHeight: valueFontSize * 1.2 }]}>{settings.winScore}</ThemedText>
                                <ThemedText style={styles.unit}>puan</ThemedText>
                            </View>
                            <TouchableOpacity
                                style={[
                                    styles.adjustButton,
                                    { width: adjustButtonSize, height: adjustButtonSize, borderRadius: adjustButtonSize / 2 }
                                ]}
                                onPress={() => updateWinScore(true)}
                            >
                                <ThemedText style={[styles.adjustText, { fontSize: adjustTextSize, lineHeight: adjustTextSize + 4 }]}>+</ThemedText>
                            </TouchableOpacity>
                        </View>
                    </View>

                    {/* Pass Limit */}
                    <View style={styles.settingCard}>
                        <View style={styles.cardHeader}>
                            <SkipForward color="#00f" size={24} />
                            <ThemedText style={styles.label}>Pas Hakkı</ThemedText>
                        </View>
                        <View style={styles.inputContainer}>
                            <TouchableOpacity
                                style={[
                                    styles.adjustButton,
                                    settings.passLimit <= 0 && styles.disabledButton,
                                    { width: adjustButtonSize, height: adjustButtonSize, borderRadius: adjustButtonSize / 2 }
                                ]}
                                onPress={() => updatePassLimit(false)}
                                disabled={settings.passLimit <= 0}
                            >
                                <ThemedText style={[styles.adjustText, { fontSize: adjustTextSize, lineHeight: adjustTextSize + 4 }]}>-</ThemedText>
                            </TouchableOpacity>
                            <View style={styles.valueContainer}>
                                <ThemedText style={[styles.value, { fontSize: valueFontSize, lineHeight: valueFontSize * 1.2 }]}>{settings.passLimit}</ThemedText>
                                <ThemedText style={styles.unit}>pas</ThemedText>
                            </View>
                            <TouchableOpacity
                                style={[
                                    styles.adjustButton,
                                    { width: adjustButtonSize, height: adjustButtonSize, borderRadius: adjustButtonSize / 2 }
                                ]}
                                onPress={() => updatePassLimit(true)}
                            >
                                <ThemedText style={[styles.adjustText, { fontSize: adjustTextSize, lineHeight: adjustTextSize + 4 }]}>+</ThemedText>
                            </TouchableOpacity>
                        </View>
                    </View>

                    {/* Difficulty */}
                    <View style={styles.settingCard}>
                        <View style={styles.cardHeader}>
                            <BarChart3 color="#00f" size={24} />
                            <ThemedText style={styles.label}>Zorluk Seviyesi</ThemedText>
                        </View>
                        <View style={styles.difficultyContainer}>
                            {DIFFICULTIES.map((diff) => {
                                const isSelected = settings.difficulty === diff.id;
                                return (
                                    <TouchableOpacity
                                        key={diff.id}
                                        style={[
                                            styles.difficultyButton,
                                            isSelected && { backgroundColor: diff.color, borderColor: diff.color }
                                        ]}
                                        onPress={() => setDifficulty(diff.id as any)}
                                    >
                                        <ThemedText style={[styles.difficultyText, isSelected && { color: '#fff' }]}>
                                            {diff.label}
                                        </ThemedText>
                                    </TouchableOpacity>
                                );
                            })}
                        </View>
                    </View>
                </ScrollView>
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
    header: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        padding: 20,
    },
    backButton: {
        padding: 10,
        backgroundColor: 'rgba(255,255,255,0.1)',
        borderRadius: 12,
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.2)',
    },
    title: {
        fontSize: 24,
        fontWeight: 'bold',
        letterSpacing: 2,
        color: '#fff',
    },
    content: {
        padding: 20,
    },
    settingCard: {
        marginBottom: 30,
        backgroundColor: '#1a1a2e',
        padding: 24,
        borderRadius: 24,
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
        shadowColor: '#000',
        shadowOffset: { width: 0, height: 4 },
        shadowOpacity: 0.3,
        shadowRadius: 8,
    },
    cardHeader: {
        flexDirection: 'row',
        alignItems: 'center',
        marginBottom: 20,
        gap: 10,
    },
    label: {
        fontSize: 18,
        color: '#ccc',
        fontWeight: '600',
        letterSpacing: 1,
    },
    inputContainer: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        backgroundColor: 'rgba(0,0,0,0.2)',
        padding: 10,
        borderRadius: 20,
    },
    adjustButton: {
        backgroundColor: '#00f',
        justifyContent: 'center',
        alignItems: 'center',
        elevation: 3,
        shadowColor: '#00f',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.5,
        shadowRadius: 10,
    },
    disabledButton: {
        backgroundColor: '#333',
        elevation: 0,
        shadowOpacity: 0,
    },
    adjustText: {
        color: '#fff',
    },
    valueContainer: {
        alignItems: 'center',
        minWidth: 100,
    },
    value: {
        fontWeight: 'bold',
        color: '#fff',
        textShadowColor: '#00f',
        textShadowOffset: { width: 0, height: 0 },
        textShadowRadius: 10,
        includeFontPadding: false, // Android fix
        textAlignVertical: 'center', // Android fix
        paddingVertical: 0, // Reset padding
        // iOS & Android: Ensure lineHeight is large enough
    },
    unit: {
        fontSize: 14,
        color: '#888',
        marginTop: 5,
    },
    difficultyContainer: {
        flexDirection: 'row',
        flexWrap: 'wrap',
        gap: 10,
        justifyContent: 'space-between',
    },
    difficultyButton: {
        width: '48%',
        paddingVertical: 15,
        borderRadius: 16,
        backgroundColor: 'rgba(255,255,255,0.05)',
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
        alignItems: 'center',
        marginBottom: 10,
    },
    difficultyText: {
        fontSize: 16,
        fontWeight: 'bold',
        color: '#aaa',
    },
    teamCountContainer: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        marginBottom: 20,
        backgroundColor: 'rgba(0,0,0,0.2)',
        borderRadius: 16,
        padding: 4,
    },
    countButton: {
        flex: 1,
        paddingVertical: 10,
        alignItems: 'center',
        borderRadius: 12,
    },
    activeCountButton: {
        backgroundColor: '#00f',
        shadowColor: '#00f',
        shadowOffset: { width: 0, height: 2 },
        shadowOpacity: 0.3,
        shadowRadius: 4,
        elevation: 2,
    },
    countText: {
        fontSize: 18,
        fontWeight: 'bold',
        color: '#666',
    },
    activeCountText: {
        color: '#fff',
    },
    teamList: {
        gap: 12,
    },
    teamInputRow: {
        flexDirection: 'row',
        alignItems: 'center',
        backgroundColor: 'rgba(255,255,255,0.05)',
        padding: 12,
        borderRadius: 16,
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.05)',
    },
    teamDot: {
        width: 12,
        height: 12,
        borderRadius: 6,
        marginRight: 12,
    },
    teamInput: {
        flex: 1,
        color: '#fff',
        fontSize: 16,
        fontWeight: '600',
        padding: 0,
    },
});
