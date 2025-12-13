import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { useRouter } from 'expo-router';
import { Briefcase, Cat, Clapperboard, Globe, Layers, Monitor, Package, Play, Settings as SettingsIcon, Shuffle, Trophy, Utensils } from 'lucide-react-native';
import React from 'react';
import { ScrollView, StatusBar, StyleSheet, TouchableOpacity, View } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useGame } from '../context/GameContext';

const CATEGORIES = [
    { id: 'mix', name: 'Karışık', icon: Shuffle, color: '#FFD700' },
    { id: 'general', name: 'Genel', icon: Layers, color: '#FF4B4B' },
    { id: 'animals', name: 'Hayvanlar', icon: Cat, color: '#FF9800' },
    { id: 'food', name: 'Yemek', icon: Utensils, color: '#795548' },
    { id: 'items', name: 'Eşya', icon: Package, color: '#607D8B' },
    { id: 'professions', name: 'Meslekler', icon: Briefcase, color: '#3F51B5' },
    { id: 'software', name: 'Yazılım', icon: Monitor, color: '#4CAF50' },
    { id: 'sports', name: 'Spor', icon: Trophy, color: '#2196F3' },
    { id: 'movies', name: 'Film', icon: Clapperboard, color: '#9C27B0' },
    { id: 'geography', name: 'Coğrafya', icon: Globe, color: '#00BCD4' },
];

export default function HomeScreen() {
    const router = useRouter();
    const { startGame, settings, setSettings } = useGame();

    const handleStart = () => {
        startGame();
        router.push('/game');
    };

    const handleSettings = () => {
        router.push('/settings');
    };

    const selectCategory = (categoryId: string) => {
        setSettings({ ...settings, category: categoryId });
    };

    return (
        <ThemedView style={styles.container}>
            <StatusBar barStyle="light-content" />
            <SafeAreaView style={styles.safeArea}>
                <View style={styles.header}>
                    <TouchableOpacity onPress={handleSettings} style={styles.settingsButton}>
                        <SettingsIcon color="#fff" size={28} />
                    </TouchableOpacity>
                </View>

                <View style={styles.content}>
                    {/* Logo Area */}
                    <View style={styles.logoContainer}>
                        <View style={styles.cardIcon}>
                            <View style={styles.cardInner}>
                                <View style={styles.cardHeader} />
                                <View style={styles.cardLine} />
                                <View style={styles.cardLine} />
                            </View>
                            <View style={styles.cardGlow} />
                        </View>
                        <ThemedText type="title" style={styles.title}>TABU</ThemedText>
                        <ThemedText style={styles.subtitle}>TÜRKÇE KELİME OYUNU</ThemedText>
                    </View>

                    {/* Category Selector */}
                    <View style={styles.categorySection}>
                        <ThemedText style={styles.sectionTitle}>KATEGORİ SEÇ</ThemedText>
                        <ScrollView
                            horizontal
                            showsHorizontalScrollIndicator={false}
                            contentContainerStyle={styles.categoryList}
                        >
                            {CATEGORIES.map((cat) => {
                                const Icon = cat.icon;
                                const isSelected = settings.category === cat.id;
                                return (
                                    <TouchableOpacity
                                        key={cat.id}
                                        style={[
                                            styles.categoryItem,
                                            isSelected && { backgroundColor: cat.color, borderColor: cat.color }
                                        ]}
                                        onPress={() => selectCategory(cat.id)}
                                        activeOpacity={0.7}
                                    >
                                        <Icon color={isSelected ? '#fff' : cat.color} size={24} />
                                        <ThemedText style={[styles.categoryName, isSelected && { color: '#fff' }]}>
                                            {cat.name}
                                        </ThemedText>
                                    </TouchableOpacity>
                                );
                            })}
                        </ScrollView>
                    </View>

                    <TouchableOpacity style={styles.startButton} onPress={handleStart} activeOpacity={0.8}>
                        <Play color="#000" size={32} fill="#000" style={{ marginRight: 10 }} />
                        <ThemedText style={styles.buttonText}>OYUNA BAŞLA</ThemedText>
                    </TouchableOpacity>
                </View>
            </SafeAreaView>
        </ThemedView>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#0f0f1a', // Darker, tech background
    },
    safeArea: {
        flex: 1,
    },
    header: {
        flexDirection: 'row',
        justifyContent: 'flex-end',
        padding: 20,
    },
    settingsButton: {
        padding: 12,
        backgroundColor: 'rgba(255,255,255,0.1)',
        borderRadius: 20,
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.2)',
    },
    content: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
        padding: 20,
        marginTop: -40,
    },
    logoContainer: {
        alignItems: 'center',
        marginBottom: 40,
    },
    cardIcon: {
        width: 100,
        height: 140,
        backgroundColor: '#1a1a2e',
        borderRadius: 16,
        transform: [{ rotate: '-10deg' }],
        marginBottom: 20,
        justifyContent: 'center',
        alignItems: 'center',
        shadowColor: '#00f',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.5,
        shadowRadius: 20,
        elevation: 10,
        borderWidth: 2,
        borderColor: '#00f',
    },
    cardGlow: {
        position: 'absolute',
        width: '100%',
        height: '100%',
        borderRadius: 16,
        backgroundColor: 'rgba(0,0,255,0.1)',
    },
    cardInner: {
        width: '70%',
        gap: 10,
        alignItems: 'center',
    },
    cardHeader: {
        width: '100%',
        height: 8,
        backgroundColor: '#FF4B4B',
        borderRadius: 4,
        marginBottom: 10,
    },
    cardLine: {
        width: '100%',
        height: 4,
        backgroundColor: 'rgba(255,255,255,0.3)',
        borderRadius: 2,
    },
    title: {
        fontSize: 72,
        fontWeight: '900',
        color: '#fff',
        letterSpacing: 8,
        lineHeight: 80,
        textShadowColor: '#00f',
        textShadowOffset: { width: 0, height: 0 },
        textShadowRadius: 20,
    },
    subtitle: {
        fontSize: 16,
        color: '#00f',
        fontWeight: 'bold',
        letterSpacing: 4,
        marginTop: 10,
        textTransform: 'uppercase',
    },
    categorySection: {
        width: '100%',
        marginBottom: 40,
    },
    sectionTitle: {
        fontSize: 14,
        color: '#aaa',
        marginBottom: 15,
        marginLeft: 10,
        letterSpacing: 1,
        fontWeight: 'bold',
    },
    categoryList: {
        paddingHorizontal: 10,
        gap: 12,
    },
    categoryItem: {
        flexDirection: 'row',
        alignItems: 'center',
        paddingHorizontal: 20,
        paddingVertical: 12,
        borderRadius: 30,
        backgroundColor: 'rgba(255,255,255,0.05)',
        borderWidth: 1,
        borderColor: 'rgba(255,255,255,0.1)',
        gap: 10,
    },
    categoryName: {
        color: '#ccc',
        fontWeight: 'bold',
        fontSize: 16,
    },
    startButton: {
        flexDirection: 'row',
        backgroundColor: '#00f', // Neon Blue
        paddingHorizontal: 40,
        paddingVertical: 20,
        borderRadius: 40,
        elevation: 8,
        shadowColor: '#00f',
        shadowOffset: { width: 0, height: 0 },
        shadowOpacity: 0.6,
        shadowRadius: 20,
        marginBottom: 30,
        alignItems: 'center',
        borderWidth: 1,
        borderColor: '#fff',
    },
    buttonText: {
        color: '#fff',
        fontSize: 20,
        fontWeight: '900',
        letterSpacing: 1,
    },
});
