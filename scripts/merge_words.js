const fs = require('fs');
const path = require('path');

const wordsPath = path.join(__dirname, '../assets/data/words.json');
const batch4Path = path.join(__dirname, '../assets/data/new_words_batch_4.json');

try {
    const words = JSON.parse(fs.readFileSync(wordsPath, 'utf8'));

    let newWords = [];
    if (fs.existsSync(batch4Path)) newWords = [...newWords, ...JSON.parse(fs.readFileSync(batch4Path, 'utf8'))];

    // Find max ID
    let maxId = 0;
    words.forEach(w => {
        const id = parseInt(w.id);
        if (!isNaN(id) && id > maxId) {
            maxId = id;
        }
    });

    // Assign new IDs
    newWords.forEach((w, index) => {
        w.id = (maxId + 1 + index).toString();
    });

    const allWords = [...words, ...newWords];

    fs.writeFileSync(wordsPath, JSON.stringify(allWords, null, 4));
    console.log(`Successfully added ${newWords.length} new words. Total words: ${allWords.length}`);

    // Cleanup
    if (fs.existsSync(batch4Path)) fs.unlinkSync(batch4Path);
    console.log('Cleaned up batch file.');

} catch (error) {
    console.error('Error merging words:', error);
    process.exit(1);
}
