pipeline {
    agent any

    environment {
        IMAGE_NAME = 'techstore-autotests'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME} .'
            }
        }

        stage('Run tests') {
            steps {
                sh '''
                    mkdir -p reports/allure-results
                    docker run --rm \
                        -v "$WORKSPACE/reports:/app/reports" \
                        ${IMAGE_NAME}
                '''
            }
        }
    }

    post {
        always {
            // Потрібен плагін Allure Jenkins Plugin
            allure includeProperties: false,
                   results: [[path: 'reports/allure-results']]
        }
    }
}
