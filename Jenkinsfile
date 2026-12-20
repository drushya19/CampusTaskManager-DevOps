pipeline {
    agent any

    environment {
        IMAGE_NAME = 'campus-task-manager'
        DOCKERHUB_CREDENTIALS = 'dockerhub-credentials'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies and Test') {
            steps {
                bat 'python -m pip install -r requirements.txt'
                bat 'python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t campus-task-manager:latest .'
            }
        }

        stage('Trivy Security Scan') {
            steps {
                bat 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --exit-code 1 --ignore-unfixed --vuln-type os,library --severity CRITICAL,HIGH campus-task-manager:latest'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USER',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    bat 'docker login -u "%DOCKERHUB_USER%" --password-stdin'
                    bat 'docker tag campus-task-manager:latest %DOCKERHUB_USER%/campus-task-manager:latest'
                    bat 'docker push %DOCKERHUB_USER%/campus-task-manager:latest'
                }
            }
        }
    }

    post {
        success {
            echo 'Campus Task Manager pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
