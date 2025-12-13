const fs = require('fs');
const path = require('path');

const wordsPath = path.join(__dirname, '../assets/data/words.json');

try {
    const rawData = fs.readFileSync(wordsPath, 'utf8');
    const words = JSON.parse(rawData);

    // Check for duplicates just in case
    const ids = new Set();
    const duplicates = [];
    words.forEach(w => {
        if (ids.has(w.id)) {
            duplicates.push(w.id);
        }
        ids.add(w.id);
    });

    if (duplicates.length > 0) {
        console.warn('Found duplicate IDs:', duplicates);
        // Fix duplicates by re-indexing
        words.forEach((w, i) => {
            w.id = (i + 1).toString();
        });
        console.log('Re-indexed all words to fix duplicates.');
    }

    const formatted = JSON.stringify(words, null, 4);
    fs.writeFileSync(wordsPath, formatted);
    console.log('Successfully re-formatted words.json. Total words:', words.length);

} catch (error) {
    console.error('Error parsing words.json:', error.message);
    // If it's a syntax error, try to print context
    if (error instanceof SyntaxError) {
        // This is hard to do without a better parser, but let's try to locate it manually if needed
        // For now, just exit
    }
    process.exit(1);
}
