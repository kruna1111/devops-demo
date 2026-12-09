pipeline {
  agent any
  environment {
    APP          = 'devops-demo'
    TEST_HOST    = 'ubuntu@172.31.6.65'
    PROD_HOST    = 'ubuntu@172.31.8.90'
    SCANNER_HOME = tool 'SonarScanner'
  }
  stages {
    stage('Unit Tests') {
      steps {
        sh '''docker run --rm -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/app -w /app python:3.11-slim sh -c "pip install -q -r requirements.txt && pytest -q -p no:cacheprovider"'''
      }
    }
    stage('SonarQube Scan') {
      steps {
        withSonarQubeEnv('SonarQube') {
          sh '$SCANNER_HOME/bin/sonar-scanner -Dsonar.projectKey=devops-demo -Dsonar.sources=. -Dsonar.exclusions=venv/**'
        }
      }
    }
    stage('Build Image') {
      steps {
        sh 'docker build --build-arg BUILD_NUMBER=$BUILD_NUMBER -t $APP:$BUILD_NUMBER .'
      }
    }
    stage('Deploy to TEST') {
      steps {
        sshagent(['app-ssh-key']) {
          sh '''
            docker save $APP:$BUILD_NUMBER | ssh -o StrictHostKeyChecking=no $TEST_HOST docker load
            ssh -o StrictHostKeyChecking=no $TEST_HOST "docker rm -f app || true; docker run -d --name app --restart unless-stopped -p 5000:5000 -e APP_ENV=TEST $APP:$BUILD_NUMBER"
            sleep 5
            ssh -o StrictHostKeyChecking=no $TEST_HOST "curl -fs http://localhost:5000/health"
          '''
        }
      }
    }
    stage('Approval for PROD') {
      steps {
        input message: 'Deploy this build to PROD?', ok: 'Deploy'
      }
    }
    stage('Deploy to PROD') {
      steps {
        sshagent(['app-ssh-key']) {
          sh '''
            docker save $APP:$BUILD_NUMBER | ssh -o StrictHostKeyChecking=no $PROD_HOST docker load
            ssh -o StrictHostKeyChecking=no $PROD_HOST "docker rm -f app || true; docker run -d --name app --restart unless-stopped -p 80:5000 -e APP_ENV=PROD $APP:$BUILD_NUMBER"
            sleep 5
            ssh -o StrictHostKeyChecking=no $PROD_HOST "curl -fs http://localhost/health"
          '''
        }
      }
    }
  }
}
