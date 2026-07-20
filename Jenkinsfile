pipeline {
    agent any
    environment {
        VM_IP = '192.168.122.80' 
        VM_USER = 'virtual1'
        IMAGE_NAME = 'fastapi-backend'
    }
    
    stages {
        stage('Git Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/airnav-aeron/fastapi-backend.git'
            }
        }
        stage('Build Docker Image') {
            steps {
                sh "docker build -t ${IMAGE_NAME}:latest ."
            }
        }
        stage('Deploy to AlmaLinux VM') {
            steps {
                sshagent(['alma-vm-ssh-key']) {
                    sh "docker save ${IMAGE_NAME}:latest > app_image.tar"
                    sh "scp -o StrictHostKeyChecking=no app_image.tar ${VM_USER}@${VM_IP}:~/"
                    sh """
                    ssh -o StrictHostKeyChecking=no ${VM_USER}@${VM_IP} '
                        set -e
                        docker load < ~/app_image.tar &&
                        rm ~/app_image.tar
                        docker stop ${IMAGE_NAME} || true
                        docker rm -f ${IMAGE_NAME} || true
                        docker run -d --name ${IMAGE_NAME} -p 127.0.0.1:8001:8000 ${IMAGE_NAME}:latest
                    '
                    """
                }
            }
        }
    }
}