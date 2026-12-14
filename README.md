# PhishGuard – Phishing URL Detection and Analysis Web Application


## 1. Introduction
PhishGuard is a web-based phishing URL detection prototype designed to identify potentially suspicious and phishing-related website URLs. It helps users analyse website links before visiting them.

The application uses predefined URL analysis rules to classify submitted URLs into three categories: Safe, Suspicious, and Phishing.

## 2. Objectives
- Identify potentially suspicious website URLs.
- Analyse URL characteristics using predefined rules.
- Display URL analysis results clearly.
- Maintain a history of previously scanned URLs.
- Create awareness about phishing websites and online security.

## 3. Technologies Used
- **HTML:** Structures the web pages.
- **CSS:** Provides website styling and layout.
- **JavaScript:** Performs URL analysis and handles application functionality.
- **Browser Local Storage:** Stores previous scan results.

## 4. Main Features
- User-friendly interface.
- URL input and validation.
- Rule-based URL analysis.
- Classification into Safe, Suspicious, and Phishing.
- Explanation of suspicious URL characteristics.
- Scan history management.

## 5. Project Structure

```text
PhishGuard/
│
├── README.md
├── index.html
├── result.html
├── history.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── script.js
```

## 6. Working Process
1. The user enters a website URL.
2. The application validates the URL.
3. JavaScript analyses the URL using predefined rules.
4. The application calculates a basic risk score.
5. The URL is classified as Safe, Suspicious, or Phishing.
6. The result and analysis details are displayed.
7. The scan is saved in browser Local Storage for future reference.

## 7. How to Run the Project
1. Download or clone the repository.
2. Open the project folder.
3. Open `index.html` in a web browser.
4. Enter a website URL in the input field.
5. Click the Scan URL button.
6. View the analysis result and scan history.

No Python or Flask installation is required.

## 8. Future Enhancements
- Machine Learning-based phishing detection.
- Integration with phishing URL threat intelligence databases.
- Improved URL feature extraction.
- More advanced risk scoring.
- Enhanced scan history management.

## 9. Disclaimer
PhishGuard is an educational rule-based prototype. Its classifications are based on predefined URL characteristics and are not guaranteed to identify every phishing website. A URL classified as Safe should not be considered completely trustworthy.

## 10. Conclusion
PhishGuard demonstrates a simple approach to identifying potentially suspicious URLs using web technologies. It aims to improve phishing awareness and encourage safer browsing practices.
