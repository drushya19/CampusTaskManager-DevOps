
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'campus-task-manager'
        DOCKERHUB_CREDENTIALS = 'dockerhub-credentials'
        DOCKERHUB_REPO = 'drushya19/campus-task-manager'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Python Tests') {
            steps {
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
                bat 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache aquasec/trivy:latest image --exit-code 1 --ignore-unfixed --vuln-type os,library --severity CRITICAL,HIGH campus-task-manager:latest'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKERHUB_USER',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {

                    bat '''
                    powershell.exe -NoProfile -NonInteractive -Command "$env:DOCKERHUB_TOKEN | docker login -u $env:DOCKERHUB_USER --password-stdin; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }"
                    '''

                    bat 'docker tag campus-task-manager:latest drushya19/campus-task-manager:latest'

                    bat 'docker push drushya19/campus-task-manager:latest'
                }
            }
        }
    }

    post {
        success {
            echo 'Campus Task Manager Jenkins Pipeline completed successfully!'
        }

        failure {
            echo 'Jenkins Pipeline failed. Check Console Output.'
        }

        always {
            echo 'Jenkins Pipeline execution finished.'
        }
    }
}
