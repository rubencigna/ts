pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                script {
                    def ext = env.BUILD_NUMBER.toString()
                    if (fileExists('Tos.java')) {
                        sh 'javac Tos.java'
                    }
                    if (fileExists('tos.py')) {
                        sh 'python3 -m py_compile tos.py'
                    }
                    if (fileExists('tos.ps1')) {
                        sh 'pwsh -Command "\$ErrorActionPreference = \'Stop\'; .\tos.ps1"'
                    }
                }
            }
        }
        stage('Test') {
            steps {
                script {
                    def failed = false
                    if (fileExists('tos.py')) {
                        sh 'python3 tos.py test > /tmp/test_output.txt'
                        def output = readFile('/tmp/test_output.txt').trim()
                        if (output != 'helloworld lala') {
                            echo "Test failed: expected 'helloworld lala', got '${output}'"
                            failed = true
                        }
                    }
                    if (fileExists('Tos.java')) {
                        sh 'javac Tos.java'
                        sh 'java Tos'
                        def output = sh(script: 'java Tos', returnStdout: true).trim()
                        if (output.trim() != 'hello') {
                            echo "Test failed: expected 'hello', got '${output}'"
                            failed = true
                        }
                    }
                    if (fileExists('tos.ps1')) {
                        def output = sh(script: 'powershell -File tos.ps1', returnStdout: true).trim()
                        if (output.trim() != 'hello') {
                            echo "Test failed: expected 'hello', got '${output}'"
                            failed = true
                        }
                    }
                    if (failed) {
                        error('Test failed')
                    }
                }
            }
        }
        stage('Summary') {
            steps {
                echo "✅ Build and test successful!"
            }
        }
    }
}
