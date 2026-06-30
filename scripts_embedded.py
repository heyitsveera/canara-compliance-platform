"""
Embedded demo data seeder — populates DB with synthetic regulations and MAPs.
"""
from datetime import datetime, timedelta
import random


def seed_demo(db):
    """Seed demo regulations, MAPs, alerts, and evidences."""
    from db.database import (
        Regulation, MAP, Evidence, Alert, User,
        RegulationStatus, MAPStatus, ValidationResult, RiskLevel
    )

    # ── Users ──────────────────────────────────────────────────────────────
    users = [
        User(email='compliance@canarabank.com', name='Ravi Chandran',
             role='chief_compliance_officer', department='Compliance',
             hashed_password='$2b$12$demo_hash', is_active=True),
        User(email='risk@canarabank.com', name='Priya Sharma',
             role='risk_manager', department='Risk Management',
             hashed_password='$2b$12$demo_hash', is_active=True),
        User(email='ciso@canarabank.com', name='Arjun Mehta',
             role='ciso', department='Information Security',
             hashed_password='$2b$12$demo_hash', is_active=True),
    ]
    for u in users:
        db.add(u)

    # ── Regulations ────────────────────────────────────────────────────────
    regs_data = [
        dict(title='Master Direction – Know Your Customer (KYC) Direction 2024 Amendment',
             authority='RBI', circular_number='RBI/2024-25/87', risk_level='high',
             summary='RBI has amended KYC directions requiring re-KYC for all medium-risk customers within 180 days and enhanced digital KYC with AI liveness detection achieving 98%+ accuracy.',
             obligations=[
                 {'id':'OBL-001','text':'Complete re-KYC for all medium-risk customers within 180 days','risk_level':'high','deadline_type':'180_days','impacted_departments':['Compliance','Retail Banking']},
                 {'id':'OBL-002','text':'Implement AI-based liveness detection for V-CIP with 98% accuracy','risk_level':'high','deadline_type':'90_days','impacted_departments':['Digital Banking']},
                 {'id':'OBL-003','text':'Upload to CKYCR within 3 working days of account opening','risk_level':'medium','deadline_type':'ongoing','impacted_departments':['Operations','Compliance']},
             ],
             impacted_departments=['Compliance','Digital Banking','Retail Banking','Operations'],
             ai_explanation='This is a high-risk regulation as re-KYC failure can lead to Section 46 penalties under Banking Regulation Act. Compliance and Digital Banking are primary owners.'),

        dict(title='Cyber Security Framework for Banks – Enhanced Guidelines 2024',
             authority='RBI', circular_number='RBI/2024-25/112', risk_level='critical',
             summary='RBI mandates enhanced cybersecurity controls including 24x7 SOC, quarterly penetration testing, and 30-minute incident response SLA for critical cyber events.',
             obligations=[
                 {'id':'OBL-001','text':'Establish Security Operations Center (SOC) with 24x7 monitoring','risk_level':'critical','deadline_type':'90_days','impacted_departments':['Information Security']},
                 {'id':'OBL-002','text':'Conduct quarterly penetration testing of all internet-facing applications','risk_level':'high','deadline_type':'90_days','impacted_departments':['Information Security','Digital Banking']},
                 {'id':'OBL-003','text':'Reduce critical cyber incident response time to 30 minutes','risk_level':'critical','deadline_type':'immediate','impacted_departments':['Information Security','Operations']},
                 {'id':'OBL-004','text':'Mandatory third-party vendor cybersecurity audit before onboarding','risk_level':'high','deadline_type':'ongoing','impacted_departments':['Information Security','Legal']},
             ],
             impacted_departments=['Information Security','Digital Banking','Operations','Legal'],
             ai_explanation='Critical regulation — breach of cybersecurity norms can trigger RBI enforcement action including business restrictions. Information Security is primary owner.'),

        dict(title='Prevention of Money Laundering – STR Filing Timeline Reduction',
             authority='RBI', circular_number='RBI/2024-25/134', risk_level='critical',
             summary='RBI has reduced STR filing timeline from 7 days to 24 hours with mandatory real-time transaction monitoring for all RTGS/NEFT transactions.',
             obligations=[
                 {'id':'OBL-001','text':'File all Suspicious Transaction Reports within 24 hours (reduced from 7 days)','risk_level':'critical','deadline_type':'immediate','impacted_departments':['Compliance','Operations']},
                 {'id':'OBL-002','text':'Deploy real-time transaction monitoring for RTGS/NEFT','risk_level':'critical','deadline_type':'60_days','impacted_departments':['Operations','Information Security']},
                 {'id':'OBL-003','text':'Automate Enhanced Due Diligence for Politically Exposed Persons','risk_level':'high','deadline_type':'90_days','impacted_departments':['Compliance','Risk Management']},
             ],
             impacted_departments=['Compliance','Operations','Risk Management'],
             ai_explanation='Critical AML regulation. Non-compliance attracts PMLA prosecution and FATF grey-listing risk for India. Immediate action required.'),

        dict(title='UPI Transaction Security and Dispute Resolution Mandate',
             authority='NPCI', circular_number='NPCI/2024/OPS/001', risk_level='medium',
             summary='NPCI mandates UPI dispute resolution within 1 business day, 99.5% fraud detection accuracy, and 99.9% system uptime for all member banks.',
             obligations=[
                 {'id':'OBL-001','text':'Resolve UPI disputes within 1 business day (reduced from 3 days)','risk_level':'medium','deadline_type':'30_days','impacted_departments':['Digital Banking','Operations']},
                 {'id':'OBL-002','text':'Achieve 99.5% UPI fraud detection accuracy','risk_level':'high','deadline_type':'60_days','impacted_departments':['Digital Banking','Information Security']},
                 {'id':'OBL-003','text':'Maintain UPI system uptime at minimum 99.9%','risk_level':'high','deadline_type':'ongoing','impacted_departments':['Digital Banking','Operations']},
             ],
             impacted_departments=['Digital Banking','Operations','Information Security'],
             ai_explanation='NPCI can impose penalties and restrict UPI operations for non-compliant banks. Digital Banking team is primary owner.'),

        dict(title='Basel III Capital Adequacy – CET1 and NSFR Requirements',
             authority='RBI', circular_number='RBI/2024-25/156', risk_level='high',
             summary='RBI mandates minimum CET1 ratio of 8%, monthly stress testing, and annual ICAAP submission as part of enhanced Basel III implementation.',
             obligations=[
                 {'id':'OBL-001','text':'Maintain minimum Common Equity Tier 1 (CET1) ratio of 8% at all times','risk_level':'high','deadline_type':'ongoing','impacted_departments':['Treasury','Finance']},
                 {'id':'OBL-002','text':'Submit ICAAP (Internal Capital Adequacy Assessment Process) annually to RBI','risk_level':'high','deadline_type':'annual','impacted_departments':['Risk Management','Finance']},
                 {'id':'OBL-003','text':'Conduct monthly stress testing under three RBI-prescribed scenarios','risk_level':'medium','deadline_type':'ongoing','impacted_departments':['Risk Management','Treasury']},
             ],
             impacted_departments=['Treasury','Finance','Risk Management'],
             ai_explanation='Capital adequacy non-compliance triggers Prompt Corrective Action (PCA) framework by RBI. Treasury and Finance are primary owners.'),

        dict(title='SEBI Corporate Governance – Board Independence Requirements',
             authority='SEBI', circular_number='SEBI/HO/CFD/2024/78', risk_level='high',
             summary='SEBI mandates at least 50% independent directors on the board of listed banking companies, with mandatory external board performance evaluation every 3 years.',
             obligations=[
                 {'id':'OBL-001','text':'Ensure minimum 50% independent directors on the board','risk_level':'high','deadline_type':'90_days','impacted_departments':['Legal','HR','Compliance']},
                 {'id':'OBL-002','text':'Conduct external board performance evaluation every 3 years','risk_level':'medium','deadline_type':'annual','impacted_departments':['HR','Audit']},
                 {'id':'OBL-003','text':'Expand trading window closure to 48 hours before earnings announcements','risk_level':'medium','deadline_type':'immediate','impacted_departments':['Compliance','Legal']},
             ],
             impacted_departments=['Legal','HR','Compliance','Audit'],
             ai_explanation='SEBI can impose penalties and trading restrictions for governance non-compliance. Legal and HR departments must coordinate board restructuring.'),

        dict(title='Digital Lending Guidelines – Fair Practices and Data Privacy',
             authority='RBI', circular_number='RBI/2024-25/178', risk_level='medium',
             summary='RBI strengthens digital lending regulations requiring explicit customer consent for data collection and prohibiting automatic credit limit increases without consent.',
             obligations=[
                 {'id':'OBL-001','text':'Obtain explicit customer consent before collecting any additional data','risk_level':'medium','deadline_type':'60_days','impacted_departments':['Digital Banking','Legal']},
                 {'id':'OBL-002','text':'Prohibit automatic credit limit increases without customer consent','risk_level':'medium','deadline_type':'30_days','impacted_departments':['Retail Banking','Digital Banking']},
             ],
             impacted_departments=['Digital Banking','Retail Banking','Legal'],
             ai_explanation='Violation of digital lending guidelines can attract consumer protection penalties and reputational damage.'),
    ]

    regs = []
    for i, rd in enumerate(regs_data):
        r = Regulation(
            title=rd['title'], authority=rd['authority'],
            circular_number=rd['circular_number'],
            effective_date=datetime.utcnow() - timedelta(days=random.randint(10, 90)),
            upload_date=datetime.utcnow() - timedelta(days=random.randint(1, 30)),
            status=RegulationStatus.ANALYZED,
            risk_level=rd['risk_level'],
            summary=rd['summary'],
            obligations=rd['obligations'],
            impacted_departments=rd['impacted_departments'],
            ai_explanation=rd['ai_explanation'],
            is_synthetic=False,
        )
        db.add(r)
        regs.append(r)
    db.flush()

    # ── MAPs ───────────────────────────────────────────────────────────────
    maps_data = [
        # KYC Regulation MAPs
        dict(reg_idx=0, title='Complete Re-KYC for All Medium-Risk Customers',
             action='Identify all medium-risk accounts and initiate systematic re-KYC through branch network and digital channels within 180 days. Set up tracking dashboard for daily progress.',
             owner='Compliance', deadline_days=180,
             criteria='100% medium-risk accounts re-verified. Documentary evidence maintained. Daily progress reports generated.',
             risk='high', priority=2, status='in_progress', progress=35),

        dict(reg_idx=0, title='Deploy AI Liveness Detection for Video KYC',
             action='Procure and integrate AI-based liveness detection solution with minimum 98% accuracy into the V-CIP platform.',
             owner='Digital Banking', deadline_days=90,
             criteria='Liveness detection operational in UAT and production. Accuracy test report showing >=98%. RBI compliance certificate.',
             risk='high', priority=1, status='in_progress', progress=55),

        dict(reg_idx=0, title='CKYCR Upload Automation Within 3 Days',
             action='Automate CKYCR data upload within 3 working days of account opening through API integration with CERSAI.',
             owner='Operations', deadline_days=60,
             criteria='100% new accounts uploaded to CKYCR within 3 days. Zero manual uploads. Integration test reports.',
             risk='medium', priority=3, status='pending_approval', progress=0),

        # Cybersecurity MAPs
        dict(reg_idx=1, title='Establish 24x7 Security Operations Center',
             action='Set up fully operational SOC with SIEM tools, threat intelligence feeds, staffed 24x7 with trained security analysts.',
             owner='Information Security', deadline_days=90,
             criteria='SOC operational 24x7. SIEM deployed. Incident response <30 minutes. Staff trained and certified.',
             risk='critical', priority=1, status='pending_approval', progress=0),

        dict(reg_idx=1, title='Quarterly Penetration Testing Program',
             action='Engage CERT-In empanelled agency for quarterly penetration testing of all internet-facing applications and network infrastructure.',
             owner='Information Security', deadline_days=30,
             criteria='Q3 2024 pentest completed. Report submitted. All critical vulnerabilities patched within 30 days.',
             risk='high', priority=2, status='in_progress', progress=70),

        dict(reg_idx=1, title='Vendor Cybersecurity Audit Framework',
             action='Create and implement mandatory cybersecurity audit framework for all third-party vendors.',
             owner='Information Security', deadline_days=45,
             criteria='Vendor security assessment framework approved. 100% new vendors assessed. Vendor risk register maintained.',
             risk='high', priority=2, status='completed', progress=100),

        # AML MAPs
        dict(reg_idx=2, title='Reduce STR Filing to 24-Hour Turnaround',
             action='Reconfigure AML transaction monitoring system to auto-generate STR alerts. Retrain AML team on 24-hour filing workflow.',
             owner='Compliance', deadline_days=-5,
             criteria='All STRs filed within 24 hours. FIU-IND integration live. AML team trained. Zero missed filings.',
             risk='critical', priority=1, status='overdue', progress=20),

        dict(reg_idx=2, title='Real-Time RTGS/NEFT Transaction Monitoring',
             action='Deploy real-time transaction monitoring for all RTGS and NEFT transactions with ML-based anomaly detection.',
             owner='Operations', deadline_days=60,
             criteria='Real-time monitoring live. Alert response <15 minutes. <0.1% false positive rate.',
             risk='critical', priority=1, status='in_progress', progress=40),

        # UPI MAPs
        dict(reg_idx=3, title='UPI Dispute Resolution in 1 Business Day',
             action='Redesign dispute resolution workflow. Implement automated dispute routing and resolution system.',
             owner='Digital Banking', deadline_days=30,
             criteria='100% UPI disputes resolved within 1 business day. NPCI compliance report. Customer satisfaction >4/5.',
             risk='medium', priority=2, status='completed', progress=100),

        dict(reg_idx=3, title='ML-Based UPI Fraud Detection at 99.5% Accuracy',
             action='Deploy machine learning fraud detection model trained on UPI transaction patterns.',
             owner='Digital Banking', deadline_days=60,
             criteria='Fraud detection model live with >99.5% accuracy. Monthly accuracy reports. Fraud incident rate reduced by 40%.',
             risk='high', priority=1, status='approved', progress=30),

        # Capital Adequacy MAPs
        dict(reg_idx=4, title='CET1 Capital Ratio Monitoring Dashboard',
             action='Build real-time CET1 ratio monitoring dashboard with alerts when ratio approaches 8.5% threshold.',
             owner='Treasury', deadline_days=45,
             criteria='Dashboard live with real-time CET1 tracking. Automated alerts at 8.5%. 3 months of RBI submissions on time.',
             risk='high', priority=2, status='in_progress', progress=75),

        dict(reg_idx=4, title='Annual ICAAP Submission to RBI',
             action='Prepare and submit Internal Capital Adequacy Assessment Process document to RBI.',
             owner='Risk Management', deadline_days=120,
             criteria='ICAAP document submitted to RBI by March 31. RBI acknowledgement received.',
             risk='high', priority=2, status='completed', progress=100),

        # SEBI MAPs
        dict(reg_idx=5, title='Board Composition: 50% Independent Directors',
             action='Review board composition. Work with Nomination Committee to onboard qualified independent directors.',
             owner='Legal', deadline_days=90,
             criteria='Board reconstituted with >=50% independent directors. BSE/NSE filing done. SEBI intimation submitted.',
             risk='high', priority=1, status='completed', progress=100),

        dict(reg_idx=5, title='Trading Window Closure Policy Update',
             action='Update insider trading policy to extend trading window closure to 48 hours before earnings announcements.',
             owner='Compliance', deadline_days=15,
             criteria='Updated ITPP policy circulated. Acknowledgements from all designated persons. Board approval obtained.',
             risk='medium', priority=2, status='completed', progress=100),
    ]

    for md in maps_data:
        reg = regs[md['reg_idx']]
        if md['status'] == 'overdue' or md.get('deadline_days', 0) < 0:
            deadline = datetime.utcnow() - timedelta(days=5)
        else:
            deadline = datetime.utcnow() + timedelta(days=md['deadline_days'])

        m = MAP(
            regulation_id=reg.id,
            title=md['title'],
            action=md['action'],
            owner_department=md['owner'],
            deadline=deadline,
            success_criteria=md['criteria'],
            risk_level=md['risk'],
            priority=md['priority'],
            status=md['status'],
            progress_percentage=md['progress'],
            risk_score=random.uniform(8, 40),
            ai_explanation=f"This MAP was generated from {reg.authority} circular {reg.circular_number}. {md['owner']} department is the primary owner based on functional alignment.",
        )
        if md['status'] == 'completed':
            m.approved_by = 'Ravi Chandran'
            m.approved_at = datetime.utcnow() - timedelta(days=random.randint(5, 30))
        db.add(m)

    db.flush()

    # ── Alerts ─────────────────────────────────────────────────────────────
    alerts = [
        Alert(alert_type='overdue', severity='critical', title='OVERDUE: STR Filing 24-Hour Turnaround',
              description='AML STR filing MAP is 5 days past deadline. Regulatory breach risk is HIGH. Immediate escalation to MD & CEO recommended.'),
        Alert(alert_type='high_risk_stalled', severity='critical', title='HIGH RISK STALLED: SOC Establishment',
              description='Critical SOC setup task has 0% progress. 90-day RBI deadline approaching. Information Security team must be escalated immediately.'),
        Alert(alert_type='missing_evidence', severity='high', title='Evidence Missing: Real-Time RTGS Monitoring',
              description='No evidence uploaded for real-time monitoring deployment. MAP at 40% progress but no supporting documentation.'),
    ]
    for a in alerts:
        db.add(a)

    # ── Evidence ───────────────────────────────────────────────────────────
    completed_or_progress_maps = [m for m in db.query(MAP).all() if m.progress_percentage and m.progress_percentage > 0]
    evidence_samples = [
        dict(file_name='STR_Filing_Log_Oct2024.xlsx', result='pass', score=0.94, by='AML Team'),
        dict(file_name='KYC_Re-verification_Report.pdf', result='pass', score=0.94, by='Compliance Team'),
        dict(file_name='Pentest_Report_Q3_2024.pdf', result='pass', score=0.88, by='Information Security'),
        dict(file_name='CET1_Dashboard_Screenshot.png', result='needs_review', score=0.62, by='Treasury'),
    ]
    for i, ev_data in enumerate(evidence_samples):
        if i >= len(completed_or_progress_maps):
            break
        target_map = completed_or_progress_maps[i]
        result_map = {'pass': ValidationResult.PASS, 'fail': ValidationResult.FAIL, 'needs_review': ValidationResult.NEEDS_REVIEW}
        ev = Evidence(
            map_id=target_map.id,
            file_name=ev_data['file_name'],
            file_path=f"./uploads/{ev_data['file_name']}",
            file_type=ev_data['file_name'].rsplit('.', 1)[-1],
            uploaded_by=ev_data['by'],
            validation_result=result_map[ev_data['result']],
            validation_score=ev_data['score'],
            ai_explanation=f"Evidence reviewed against success criteria for {target_map.title}.",
        )
        db.add(ev)
        db.commit()
    print("✅ Demo data seeded successfully")
