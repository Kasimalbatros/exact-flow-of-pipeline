pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = "flask_todo:${env.BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'master', url: 'https://github.com/Kasimalbatros/exact-flow-of-pipeline.git'
            }
        }

        stage('Build') {
            steps {
                sh "docker build -t ${DOCKER_IMAGE} ."
            }
        }

        stage('Unit Test') {
            steps {
                sh 'pytest tests/unit'
            }
        }

        stage('Integration Test') {
            steps {
                sh 'pytest tests/integration'
            }
        }

        stage('API Test') {
            steps {
                sh 'pytest tests/api'
            }
        }

        stage('Deploy') {
            steps {
                sh "docker run -d -p 8080:8080 ${DOCKER_IMAGE}"
            }
        }
    }

    post {
        always {
            sh 'docker system prune -f'
        }
        success {
            echo 'Pipeline succeeded!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}

