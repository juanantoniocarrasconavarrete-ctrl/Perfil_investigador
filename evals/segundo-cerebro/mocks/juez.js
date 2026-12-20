module.exports = class { id() { return 'mock-juez'; } async callApi() { return { output: '{"pass": true, "score": 1, "reason": "mock"}' }; } };
