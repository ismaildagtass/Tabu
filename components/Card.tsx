import React from 'react';
import { Dimensions, StyleSheet, Text, View } from 'react-native';
import { Card as CardType } from '../context/GameContext';

const { width } = Dimensions.get('window');

interface CardProps {
    card: CardType;
}

export function Card({ card }: CardProps) {
    return (
        <View style={styles.cardWrapper}>
            <View style={styles.card}>
                {/* Header Pattern */}
                <View style={styles.headerPattern}>
                    <View style={styles.headerDot} />
                    <View style={styles.headerDot} />
                    <View style={styles.headerDot} />
                </View>

                <View style={styles.mainWordContainer}>
                    <Text style={styles.mainWord}>
                        {card.word.toLocaleUpperCase('tr-TR')}
                    </Text>
                </View>

                <View style={styles.separator}>
                    <View style={styles.separatorLine} />
                    <View style={styles.separatorDiamond} />
                    <View style={styles.separatorLine} />
                </View>

                <View style={styles.forbiddenContainer}>
                    {card.forbidden.map((word, index) => (
                        <Text key={index} style={styles.forbiddenWord}>
                            {word.toLocaleUpperCase('tr-TR')}
                        </Text>
                    ))}
                </View>

                {/* Footer Pattern */}
                <View style={styles.footerPattern} />
            </View>
        </View>
    );
}

const styles = StyleSheet.create({
    cardWrapper: {
        shadowColor: '#000',
        shadowOffset: { width: 0, height: 10 },
        shadowOpacity: 0.3,
        shadowRadius: 20,
        elevation: 10,
    },
    card: {
        backgroundColor: '#fff',
        width: width * 0.85,
        height: width * 1.2,
        borderRadius: 24,
        padding: 24,
        alignItems: 'center',
        borderWidth: 8,
        borderColor: '#fff',
        overflow: 'hidden',
    },
    headerPattern: {
        flexDirection: 'row',
        marginBottom: 20,
        gap: 8,
    },
    headerDot: {
        width: 8,
        height: 8,
        borderRadius: 4,
        backgroundColor: '#FF4B4B',
        opacity: 0.5,
    },
    mainWordContainer: {
        width: '100%',
        alignItems: 'center',
        backgroundColor: '#FF4B4B',
        borderRadius: 16,
        paddingVertical: 20,
        paddingHorizontal: 10,
        marginBottom: 20,
        shadowColor: '#FF4B4B',
        shadowOffset: { width: 0, height: 4 },
        shadowOpacity: 0.3,
        shadowRadius: 8,
        elevation: 5,
    },
    mainWord: {
        fontSize: 36,
        fontWeight: '900',
        color: '#fff',
        textAlign: 'center',
        letterSpacing: 1,
    },
    separator: {
        flexDirection: 'row',
        alignItems: 'center',
        width: '80%',
        marginVertical: 10,
    },
    separatorLine: {
        flex: 1,
        height: 2,
        backgroundColor: '#eee',
    },
    separatorDiamond: {
        width: 8,
        height: 8,
        backgroundColor: '#FF4B4B',
        transform: [{ rotate: '45deg' }],
        marginHorizontal: 10,
    },
    forbiddenContainer: {
        flex: 1,
        justifyContent: 'space-evenly',
        width: '100%',
        alignItems: 'center',
        paddingVertical: 10,
    },
    forbiddenWord: {
        fontSize: 24,
        color: '#333',
        fontWeight: '700',
        letterSpacing: 0.5,
    },
    footerPattern: {
        position: 'absolute',
        bottom: 0,
        width: '100%',
        height: 6,
        backgroundColor: '#FF4B4B',
        opacity: 0.1,
    },
});
