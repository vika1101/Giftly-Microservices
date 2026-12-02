
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Отримання коду Giftly'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"D:\\Python311\\python.exe" -m venv .venv-ci'
                bat '".venv-ci\\Scripts\\python.exe" -m pip install --upgrade pip'
                bat '".venv-ci\\Scripts\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Build and Deploy') {
    steps {
        bat '"C:\\Users\\user\\AppData\\Local\\Programs\\DockerDesktop\\resources\\cli-plugins\\docker-compose.exe" -p giftly-microservices -f docker-compose.yml up -d --build'
    }
    }

        stage('Health Check') {
            steps {
                powershell '''
                    $urls = @(
                        "http://localhost:5001/health",
                        "http://localhost:5002/health",
                        "http://localhost:5003/health"
                    )

                    foreach ($url in $urls) {
                        $success = $false

                        for ($i = 0; $i -lt 15; $i++) {
                            try {
                                $response = Invoke-WebRequest -Uri $url -UseBasicParsing
                                if ($response.StatusCode -eq 200) {
                                    Write-Host "$url is OK"
                                    $success = $true
                                    break
                                }
                            }
                            catch {
                                Start-Sleep -Seconds 2
                            }
                        }

                        if (-not $success) {
                            throw "Service is not responding: $url"
                        }
                    }
                '''
            }
        }

        stage('Run Tests') {
            steps {
                bat '".venv-ci\\Scripts\\python.exe" -m pytest -v tests --junitxml=test-results.xml'
            }
        }
       stage('Delivery') {
    steps {
        echo 'Доставка проєкту у папку cargo'

        bat '''
            if not exist "D:\\cargo" mkdir "D:\\cargo"

            robocopy "%WORKSPACE%" "D:\\cargo" /E /XD .git .venv-ci __pycache__ .pytest_cache

            set "RC=%ERRORLEVEL%"
            if %RC% GEQ 8 exit /b %RC%
            exit /b 0
        '''
    }
}
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-results.xml'
        }
        success {
            echo 'Giftly CI/CD pipeline completed successfully!'
        }
        failure {
            echo 'Giftly CI/CD pipeline failed!'
        }
    }
}
