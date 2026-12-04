global.window = {};
require('./timeline.js');
process.stdout.write(JSON.stringify(window.FILM, null, 2) + '\n');
