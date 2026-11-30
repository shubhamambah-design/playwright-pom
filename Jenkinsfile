pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -la'
            }
        }

        stage('Create Environment') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Install Browser') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m playwright install chromium
                '''
            }
        }

        stage('Run Tests') {
    steps {
        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
            sh '''
                . .venv/bin/activate
                pytest -o addopts="" --browser chromium --base-url https://www.facebook.com --alluredir=allure-results --clean-alluredir -v tests/test_facebook_login.py
            '''
        }
    }
}
        stage('Allure Report') {
            steps {
                allure includeProperties: false, results: [[path: 'allure-results']]
            }
        }
    }

    post {
        always {
            echo 'Pipeline finished'
        }
        success {
            echo 'All tests passed'
        }
        failure {
            echo 'Something failed, check the Allure report'
        }
    }
}