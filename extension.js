const vscode = require('vscode');

/**
 * DualCode VS Code Extension v1.0
 * Provides syntax highlighting and language support for DualCode files
 */

/**
 * Activate the extension
 * Called when the extension is loaded
 */
function activate(context) {
    console.log('DualCode extension is now active!');

    // Show welcome message
    vscode.window.showInformationMessage('🇮🇹🇬🇧 Welcome to DualCode v1.0!');

    // Optional: Add command to show language info
    let disposable = vscode.commands.registerCommand('dualcode.getInfo', function() {
        vscode.window.showInformationMessage(
            'DualCode v1.0 - Bilingual Educational Programming Language\n' +
            'Use .dual extension for DualCode files\n' +
            'Run "dual --help" for CLI usage'
        );
    });

    context.subscriptions.push(disposable);
}

/**
 * Deactivate the extension
 */
function deactivate() {
    console.log('DualCode extension deactivated');
}

module.exports = {
    activate,
    deactivate
};
