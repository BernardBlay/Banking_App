from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QTableWidget, 
                            QTableWidgetItem, QMessageBox, QTabWidget, QTextEdit,
                            QGroupBox, QFormLayout, QCheckBox, QComboBox)
from PyQt6.QtCore import Qt
from banking_app.core.security.fraud import SecurityManager, AlertLevel
from banking_app.core.security.biometric import BiometricManager


class FraudMonitoringTab(QWidget):
    def __init__(self, security_manager: SecurityManager):
        super().__init__()
        self.security_manager = security_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Account selection
        account_layout = QHBoxLayout()
        account_layout.addWidget(QLabel("Account Number:"))
        self.account_input = QLineEdit()
        self.account_input.setText("ATM001")
        account_layout.addWidget(self.account_input)
        
        load_btn = QPushButton("Load Alerts")
        load_btn.clicked.connect(self._load_alerts)
        account_layout.addWidget(load_btn)
        
        layout.addLayout(account_layout)
        
        # Alerts table
        self.alerts_table = QTableWidget()
        self.alerts_table.setColumnCount(6)
        self.alerts_table.setHorizontalHeaderLabels([
            "Alert ID", "Type", "Level", "Description", "Date", "Status"
        ])
        layout.addWidget(self.alerts_table)
        
        # Alert actions
        action_layout = QHBoxLayout()
        resolve_btn = QPushButton("Resolve Selected Alert")
        resolve_btn.clicked.connect(self._resolve_alert)
        action_layout.addWidget(resolve_btn)
        
        unblock_btn = QPushButton("Unblock Account")
        unblock_btn.clicked.connect(self._unblock_account)
        action_layout.addWidget(unblock_btn)
        
        layout.addLayout(action_layout)
        
        self.setLayout(layout)

    def _load_alerts(self) -> None:
        try:
            account_number = self.account_input.text()
            alerts = self.security_manager.get_active_alerts(account_number)
            
            self.alerts_table.setRowCount(len(alerts))
            
            for row, alert in enumerate(alerts):
                self.alerts_table.setItem(row, 0, QTableWidgetItem(alert.alert_id))
                self.alerts_table.setItem(row, 1, QTableWidgetItem(alert.alert_type))
                self.alerts_table.setItem(row, 2, QTableWidgetItem(alert.level.value))
                self.alerts_table.setItem(row, 3, QTableWidgetItem(alert.description))
                self.alerts_table.setItem(row, 4, QTableWidgetItem(alert.created_date.strftime("%Y-%m-%d %H:%M")))
                self.alerts_table.setItem(row, 5, QTableWidgetItem("Active" if not alert.resolved else "Resolved"))
                
                # Color code by alert level
                if alert.level == AlertLevel.CRITICAL:
                    for col in range(6):
                        self.alerts_table.item(row, col).setBackground(Qt.GlobalColor.red)
                elif alert.level == AlertLevel.HIGH:
                    for col in range(6):
                        self.alerts_table.item(row, col).setBackground(Qt.GlobalColor.yellow)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _resolve_alert(self) -> None:
        try:
            current_row = self.alerts_table.currentRow()
            if current_row < 0:
                QMessageBox.warning(self, "Warning", "Please select an alert to resolve")
                return
            
            alert_id = self.alerts_table.item(current_row, 0).text()
            self.security_manager.resolve_alert(alert_id)
            
            QMessageBox.information(self, "Success", "Alert resolved successfully")
            self._load_alerts()  # Refresh the table
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _unblock_account(self) -> None:
        try:
            account_number = self.account_input.text()
            self.security_manager.unblock_account(account_number)
            
            QMessageBox.information(self, "Success", f"Account {account_number} unblocked")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class BiometricSetupTab(QWidget):
    def __init__(self, biometric_manager: BiometricManager):
        super().__init__()
        self.biometric_manager = biometric_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # User registration
        reg_group = QGroupBox("Register Biometric Authentication")
        reg_layout = QFormLayout()
        
        self.user_id_input = QLineEdit()
        self.user_id_input.setText("USER001")
        reg_layout.addRow("User ID:", self.user_id_input)
        
        self.fingerprint_check = QCheckBox("Enable Fingerprint")
        reg_layout.addRow(self.fingerprint_check)
        
        self.face_check = QCheckBox("Enable Face Recognition")
        reg_layout.addRow(self.face_check)
        
        register_btn = QPushButton("Register Biometrics")
        register_btn.clicked.connect(self._register_biometrics)
        reg_layout.addRow(register_btn)
        
        reg_group.setLayout(reg_layout)
        layout.addWidget(reg_group)
        
        # Authentication test
        auth_group = QGroupBox("Test Authentication")
        auth_layout = QFormLayout()
        
        self.auth_user_id = QLineEdit()
        self.auth_user_id.setText("USER001")
        auth_layout.addRow("User ID:", self.auth_user_id)
        
        self.auth_type = QComboBox()
        self.auth_type.addItems(["Fingerprint", "Face"])
        auth_layout.addRow("Auth Type:", self.auth_type)
        
        self.biometric_data = QLineEdit()
        self.biometric_data.setPlaceholderText("Enter biometric data (simulated)")
        auth_layout.addRow("Biometric Data:", self.biometric_data)
        
        test_btn = QPushButton("Test Authentication")
        test_btn.clicked.connect(self._test_authentication)
        auth_layout.addRow(test_btn)
        
        auth_group.setLayout(auth_layout)
        layout.addWidget(auth_group)
        
        # Status display
        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setMaximumHeight(150)
        layout.addWidget(self.status_text)
        
        self.setLayout(layout)

    def _register_biometrics(self) -> None:
        try:
            user_id = self.user_id_input.text()
            fingerprint_data = "sample_fingerprint_data" if self.fingerprint_check.isChecked() else None
            face_data = "sample_face_data" if self.face_check.isChecked() else None
            
            if not fingerprint_data and not face_data:
                QMessageBox.warning(self, "Warning", "Please select at least one biometric type")
                return
            
            self.biometric_manager.register_user_biometrics(user_id, fingerprint_data, face_data)
            
            status = f"Biometric registration successful for user {user_id}\n"
            if fingerprint_data:
                status += "- Fingerprint authentication enabled\n"
            if face_data:
                status += "- Face recognition enabled\n"
            
            self.status_text.append(status)
            QMessageBox.information(self, "Success", "Biometric authentication registered successfully")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _test_authentication(self) -> None:
        try:
            user_id = self.auth_user_id.text()
            auth_type = self.auth_type.currentText()
            biometric_data = self.biometric_data.text()
            
            if not biometric_data:
                QMessageBox.warning(self, "Warning", "Please enter biometric data")
                return
            
            if auth_type == "Fingerprint":
                success = self.biometric_manager.authenticate_fingerprint(user_id, biometric_data)
            else:
                success = self.biometric_manager.authenticate_face(user_id, biometric_data)
            
            status = f"Authentication test for {user_id} ({auth_type}): {'SUCCESS' if success else 'FAILED'}\n"
            self.status_text.append(status)
            
            if success:
                QMessageBox.information(self, "Success", "Authentication successful!")
            else:
                QMessageBox.warning(self, "Failed", "Authentication failed!")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class SecurityDashboardTab(QWidget):
    def __init__(self, security_manager: SecurityManager):
        super().__init__()
        self.security_manager = security_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Security overview
        overview_group = QGroupBox("Security Overview")
        overview_layout = QVBoxLayout()
        
        self.overview_text = QTextEdit()
        self.overview_text.setReadOnly(True)
        self.overview_text.setMaximumHeight(200)
        overview_layout.addWidget(self.overview_text)
        
        refresh_btn = QPushButton("Refresh Overview")
        refresh_btn.clicked.connect(self._refresh_overview)
        overview_layout.addWidget(refresh_btn)
        
        overview_group.setLayout(overview_layout)
        layout.addWidget(overview_group)
        
        # All alerts table
        self.all_alerts_table = QTableWidget()
        self.all_alerts_table.setColumnCount(6)
        self.all_alerts_table.setHorizontalHeaderLabels([
            "Alert ID", "Account", "Type", "Level", "Description", "Date"
        ])
        layout.addWidget(self.all_alerts_table)
        
        self.setLayout(layout)
        self._refresh_overview()

    def _refresh_overview(self) -> None:
        try:
            all_alerts = self.security_manager.get_active_alerts()
            
            # Count alerts by level
            alert_counts = {level: 0 for level in AlertLevel}
            for alert in all_alerts:
                alert_counts[alert.level] += 1
            
            overview = f"""Security Dashboard Overview
            
Total Active Alerts: {len(all_alerts)}
- Critical: {alert_counts[AlertLevel.CRITICAL]}
- High: {alert_counts[AlertLevel.HIGH]}
- Medium: {alert_counts[AlertLevel.MEDIUM]}
- Low: {alert_counts[AlertLevel.LOW]}

Blocked Accounts: {len(self.security_manager._blocked_accounts)}
"""
            
            self.overview_text.setText(overview)
            
            # Update alerts table
            self.all_alerts_table.setRowCount(len(all_alerts))
            
            for row, alert in enumerate(all_alerts):
                self.all_alerts_table.setItem(row, 0, QTableWidgetItem(alert.alert_id))
                self.all_alerts_table.setItem(row, 1, QTableWidgetItem(alert.account_number))
                self.all_alerts_table.setItem(row, 2, QTableWidgetItem(alert.alert_type))
                self.all_alerts_table.setItem(row, 3, QTableWidgetItem(alert.level.value))
                self.all_alerts_table.setItem(row, 4, QTableWidgetItem(alert.description))
                self.all_alerts_table.setItem(row, 5, QTableWidgetItem(alert.created_date.strftime("%Y-%m-%d %H:%M")))
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class SecurityTab(QWidget):
    def __init__(self):
        super().__init__()
        self.security_manager = SecurityManager()
        self.biometric_manager = BiometricManager()
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        tabs = QTabWidget()
        tabs.addTab(FraudMonitoringTab(self.security_manager), "Fraud Monitoring")
        tabs.addTab(BiometricSetupTab(self.biometric_manager), "Biometric Setup")
        tabs.addTab(SecurityDashboardTab(self.security_manager), "Security Dashboard")
        
        layout.addWidget(tabs)
        self.setLayout(layout)
