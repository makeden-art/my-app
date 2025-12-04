pipeline {
    agent any

    environment {
        APP_SERVER = '192.168.88.37'  // ЗАМЕНИ на IP твоей ВМ dev
        APP_USER   = 'deploy'
        APP_DIR    = '/home/deploy/my-app'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker image on app-server') {
            steps {
                sshagent (credentials: ['deploy-ssh-app-server']) {
                    sh """
                    ssh -o StrictHostKeyChecking=no ${APP_USER}@${APP_SERVER} '
                      set -e
                      cd ${APP_DIR} || (git clone ${env.GIT_URL} ${APP_DIR} && cd ${APP_DIR})
                      git fetch --all
                      git reset --hard origin/main
                      docker build -t my-app:latest .
                    '
                    """
                }
            }
        }

        stage('Deploy container') {
            steps {
                sshagent (credentials: ['deploy-ssh-app-server']) {
                    sh """
                    ssh -o StrictHostKeyChecking=no ${APP_USER}@${APP_SERVER} '
                      set -e
                      docker rm -f my-app || true
                      docker run -d --name my-app -p 8000:8000 my-app:latest
                    '
                    """
                }
            }
        }
    }
}
