import * as Haptics from 'expo-haptics';
import { Check, SkipForward, X } from 'lucide-react-native';
import React from 'react';
import { StyleSheet, Text, TouchableOpacity, View } from 'react-native';

interface GameControlsProps {
    onTaboo: () => void;
    onPass: () => void;
    onCorrect: () => void;
    passCount: number;
    maxPass: number;
}

export function GameControls({ onTaboo, onPass, onCorrect, passCount, maxPass }: GameControlsProps) {
    const passesLeft = maxPass - passCount;
    const canPass = passesLeft > 0;

    const handlePress = (action: () => void, type: Haptics.ImpactFeedbackStyle) => {
        Haptics.impactAsync(type);
        action();
    };

    return (
        <View style={styles.container}>
            <View style={styles.controls}>
                <TouchableOpacity
                    style={[styles.button, styles.tabooButton]}
                    onPress={() => handlePress(onTaboo, Haptics.ImpactFeedbackStyle.Heavy)}
                    activeOpacity={0.7}
                >
                    <X color="#fff" size={32} />
                    <Text style={styles.buttonLabel}>TABU</Text>
                </TouchableOpacity>

                <View style={styles.passContainer}>
                    <TouchableOpacity
                        style={[styles.button, styles.passButton, !canPass && styles.disabledButton]}
                        onPress={() => canPass && handlePress(onPass, Haptics.ImpactFeedbackStyle.Medium)}
                        activeOpacity={canPass ? 0.7 : 1}
                        disabled={!canPass}
                    >
                        <SkipForward color="#fff" size={32} />
                        <Text style={styles.buttonLabel}>PAS</Text>
                    </TouchableOpacity>
                    <View style={styles.passBadge}>
                        <Text style={styles.passText}>{passesLeft}</Text>
                    </View>
                </View>

                <TouchableOpacity
                    style={[styles.button, styles.correctButton]}
                    onPress={() => handlePress(onCorrect, Haptics.ImpactFeedbackStyle.Light)}
                    activeOpacity={0.7}
                >
                    <Check color="#fff" size={32} />
                    <Text style={styles.buttonLabel}>DOĞRU</Text>
                </TouchableOpacity>
            </View>
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        width: '100%',
        paddingBottom: 40,
    },
    controls: {
        flexDirection: 'row',
        justifyContent: 'space-around',
        paddingHorizontal: 20,
        width: '100%',
    },
    button: {
        width: 80,
        height: 80,
        borderRadius: 40,
        justifyContent: 'center',
        alignItems: 'center',
        elevation: 8,
        shadowColor: '#000',
        shadowOffset: { width: 0, height: 4 },
        shadowOpacity: 0.3,
        shadowRadius: 6,
    },
    buttonLabel: {
        color: '#fff',
        fontSize: 10,
        fontWeight: 'bold',
        marginTop: 5,
        includeFontPadding: false,
        textAlignVertical: 'center',
    },
    tabooButton: {
        backgroundColor: '#FF4B4B',
    },
    passButton: {
        backgroundColor: '#FFD700',
    },
    correctButton: {
        backgroundColor: '#4CAF50',
    },
    disabledButton: {
        backgroundColor: '#ccc',
        elevation: 0,
        shadowOpacity: 0,
    },
    passContainer: {
        position: 'relative',
    },
    passBadge: {
        position: 'absolute',
        top: -5,
        right: -5,
        backgroundColor: '#333',
        width: 24,
        height: 24,
        borderRadius: 12,
        justifyContent: 'center',
        alignItems: 'center',
        borderWidth: 2,
        borderColor: '#fff',
    },
    passText: {
        color: '#fff',
        fontSize: 12,
        fontWeight: 'bold',
        includeFontPadding: false,
        textAlignVertical: 'center',
    },
});
