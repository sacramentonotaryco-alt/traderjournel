from flask import Blueprint, jsonify, request
from src.models.user import db
from src.models.trading import TradingJournal, Quiz, QuizResult, UserProgress, AIInsight
from datetime import datetime, timedelta
import openai
import json
import random

ai_mentor_bp = Blueprint('ai_mentor', __name__)

# AI Mentoring System
@ai_mentor_bp.route('/ai-mentor/daily-feedback', methods=['POST'])
def generate_daily_feedback():
    """Generate personalized daily feedback based on user's progress and performance"""
    try:
        data = request.json
        user_id = data.get('user_id', 1)
        
        # Get user's recent activity
        progress = UserProgress.query.filter_by(user_id=user_id).first()
        recent_entries = TradingJournal.query.filter_by(user_id=user_id).filter(
            TradingJournal.trade_date >= datetime.utcnow() - timedelta(days=7)
        ).all()
        recent_quizzes = QuizResult.query.filter_by(user_id=user_id).filter(
            QuizResult.completed_at >= datetime.utcnow() - timedelta(days=7)
        ).all()
        
        # Analyze performance patterns
        feedback_points = []
        
        # Progress analysis
        if progress:
            if progress.current_week > 1:
                feedback_points.append(f"You're making excellent progress in Week {progress.current_week}!")
            
            # Study time analysis
            if progress.total_study_hours > 30:
                feedback_points.append("Your dedication to studying is impressive. Keep up the consistent effort!")
            elif progress.total_study_hours < 10:
                feedback_points.append("Consider increasing your study time to maximize learning outcomes.")
        
        # Trading journal analysis
        if recent_entries:
            profitable_trades = [e for e in recent_entries if e.profit_loss and e.profit_loss > 0]
            win_rate = len(profitable_trades) / len(recent_entries) * 100
            
            if win_rate >= 70:
                feedback_points.append(f"Excellent win rate of {win_rate:.0f}% this week! Your AVWAP analysis is paying off.")
            elif win_rate >= 50:
                feedback_points.append(f"Good win rate of {win_rate:.0f}%. Focus on refining your entry criteria.")
            else:
                feedback_points.append("Consider reviewing your trade setups. Remember: 'Only Price Pays' - focus on objective price action.")
            
            # Emotional state analysis
            emotional_states = [e.emotional_state for e in recent_entries if e.emotional_state]
            if 'Impatient' in emotional_states or 'Anxious' in emotional_states:
                feedback_points.append("I notice some emotional challenges in your recent trades. Practice mindfulness exercises before trading.")
        
        # Quiz performance analysis
        if recent_quizzes:
            avg_score = sum(q.score for q in recent_quizzes) / len(recent_quizzes)
            if avg_score >= 85:
                feedback_points.append(f"Outstanding quiz performance with {avg_score:.0f}% average! Your knowledge is solid.")
            elif avg_score >= 70:
                feedback_points.append(f"Good quiz performance at {avg_score:.0f}%. Review areas where you scored lower.")
            else:
                feedback_points.append("Quiz scores suggest you need more study time. Focus on understanding core concepts.")
        
        # Generate personalized recommendations
        recommendations = []
        
        if progress and progress.current_week <= 5:
            recommendations.append("Focus on mastering AVWAP concepts - they're fundamental to Brian Shannon's methodology.")
        elif progress and progress.current_week <= 8:
            recommendations.append("Practice identifying high-probability setups using multiple timeframe analysis.")
        else:
            recommendations.append("Start developing your personal trading system based on what you've learned.")
        
        # Create comprehensive feedback
        feedback = {
            'date': datetime.utcnow().isoformat(),
            'summary': "Daily AI Mentor Feedback",
            'feedback_points': feedback_points[:3],  # Limit to top 3 points
            'recommendations': recommendations[:2],  # Limit to top 2 recommendations
            'motivational_message': get_motivational_message(),
            'focus_areas': get_focus_areas_for_week(progress.current_week if progress else 1)
        }
        
        return jsonify(feedback)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_mentor_bp.route('/ai-mentor/trade-review', methods=['POST'])
def ai_trade_review():
    """Provide AI-powered analysis of a specific trade"""
    try:
        data = request.json
        trade_id = data.get('trade_id')
        
        if not trade_id:
            return jsonify({'error': 'Trade ID required'}), 400
        
        trade = TradingJournal.query.get_or_404(trade_id)
        
        # Analyze the trade
        analysis = {
            'trade_id': trade_id,
            'symbol': trade.symbol,
            'strategy': trade.strategy,
            'outcome': 'Profitable' if trade.profit_loss and trade.profit_loss > 0 else 'Loss',
            'analysis': generate_trade_analysis(trade),
            'lessons': generate_trade_lessons(trade),
            'improvement_suggestions': generate_improvement_suggestions(trade)
        }
        
        return jsonify(analysis)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_mentor_bp.route('/ai-mentor/quiz-generation', methods=['POST'])
def generate_adaptive_quiz():
    """Generate adaptive quiz questions based on user's weak areas"""
    try:
        data = request.json
        user_id = data.get('user_id', 1)
        week_number = data.get('week_number', 1)
        
        # Analyze user's quiz history to identify weak areas
        past_quizzes = QuizResult.query.filter_by(user_id=user_id).all()
        weak_areas = identify_weak_areas(past_quizzes)
        
        # Generate targeted questions
        questions = generate_targeted_questions(week_number, weak_areas)
        
        # Create and save quiz
        quiz = Quiz(
            week_number=week_number,
            day_number=1,  # Adaptive quiz
            title=f"Adaptive Quiz - Week {week_number}",
            questions=questions
        )
        db.session.add(quiz)
        db.session.commit()
        
        return jsonify({
            'quiz_id': quiz.id,
            'title': quiz.title,
            'questions': questions,
            'focus_areas': weak_areas,
            'adaptive': True
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_mentor_bp.route('/ai-mentor/learning-path', methods=['POST'])
def generate_personalized_learning_path():
    """Generate a personalized learning path based on user's progress and performance"""
    try:
        data = request.json
        user_id = data.get('user_id', 1)
        
        # Get user data
        progress = UserProgress.query.filter_by(user_id=user_id).first()
        quiz_results = QuizResult.query.filter_by(user_id=user_id).all()
        journal_entries = TradingJournal.query.filter_by(user_id=user_id).all()
        
        # Analyze strengths and weaknesses
        strengths = []
        weaknesses = []
        
        # Quiz analysis
        if quiz_results:
            avg_score = sum(q.score for q in quiz_results) / len(quiz_results)
            if avg_score >= 85:
                strengths.append("Strong theoretical knowledge")
            elif avg_score < 70:
                weaknesses.append("Need to strengthen theoretical foundations")
        
        # Trading performance analysis
        if journal_entries:
            profitable_trades = [e for e in journal_entries if e.profit_loss and e.profit_loss > 0]
            if profitable_trades:
                win_rate = len(profitable_trades) / len(journal_entries) * 100
                if win_rate >= 70:
                    strengths.append("Excellent trade execution")
                elif win_rate < 50:
                    weaknesses.append("Need to improve trade selection criteria")
        
        # Generate learning path
        learning_path = {
            'current_week': progress.current_week if progress else 1,
            'strengths': strengths,
            'weaknesses': weaknesses,
            'recommended_focus': get_recommended_focus(progress, quiz_results, journal_entries),
            'next_milestones': get_next_milestones(progress.current_week if progress else 1),
            'study_plan': generate_study_plan(weaknesses)
        }
        
        return jsonify(learning_path)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_mentor_bp.route('/ai-mentor/motivation', methods=['GET'])
def get_daily_motivation():
    """Get daily motivational message and trading wisdom"""
    try:
        user_id = request.args.get('user_id', 1)
        
        # Get user progress for personalization
        progress = UserProgress.query.filter_by(user_id=user_id).first()
        
        motivation = {
            'quote': get_trading_quote(),
            'daily_tip': get_daily_tip(progress.current_week if progress else 1),
            'shannon_wisdom': get_shannon_wisdom(),
            'mindset_reminder': get_mindset_reminder()
        }
        
        return jsonify(motivation)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Helper functions
def get_motivational_message():
    messages = [
        "Remember: discipline and patience are your greatest assets in trading.",
        "Every loss is a lesson. Every win is validation of your process.",
        "Focus on the process, not the outcome. Trust your analysis.",
        "Brian Shannon's wisdom: 'Only Price Pays' - let the charts guide you.",
        "Consistency in your approach will lead to consistent results."
    ]
    return random.choice(messages)

def get_focus_areas_for_week(week):
    focus_areas = {
        1: ["Chart reading basics", "Trend identification", "Support/resistance"],
        2: ["Options terminology", "Basic strategies", "Risk/reward calculation"],
        3: ["AVWAP fundamentals", "Anchor point selection", "Price action interpretation"],
        4: ["Spread strategies", "Risk management", "Position sizing"],
        5: ["Advanced AVWAP", "Multi-timeframe analysis", "Entry/exit timing"],
        6: ["Risk management", "Position sizing", "Capital preservation"],
        7: ["Complex strategies", "Strategy selection", "Market conditions"],
        8: ["AI tools integration", "Market scanning", "Pattern recognition"],
        9: ["Trading psychology", "Emotional control", "Journaling discipline"],
        10: ["Advanced AI applications", "Predictive analytics", "Technology integration"],
        11: ["System development", "Backtesting", "Performance optimization"],
        12: ["Continuous improvement", "Professional development", "Mastery mindset"]
    }
    return focus_areas.get(week, ["General trading concepts"])

def generate_trade_analysis(trade):
    """Generate AI analysis of a specific trade"""
    analysis_points = []
    
    # Strategy analysis
    if trade.strategy == "Long Call":
        analysis_points.append("Long call strategy chosen - bullish directional bet.")
    elif trade.strategy == "Bear Put Spread":
        analysis_points.append("Bear put spread - defined risk bearish strategy.")
    
    # AVWAP context analysis
    if trade.avwap_context:
        if "bounce" in trade.avwap_context.lower():
            analysis_points.append("Good use of AVWAP as support level.")
        elif "above" in trade.avwap_context.lower():
            analysis_points.append("Entry timing could be improved - consider AVWAP relationship.")
    
    # Emotional state analysis
    if trade.emotional_state:
        if trade.emotional_state.lower() in ["confident", "calm"]:
            analysis_points.append("Excellent emotional control during trade execution.")
        elif trade.emotional_state.lower() in ["impatient", "anxious"]:
            analysis_points.append("Emotional state may have impacted decision-making.")
    
    return analysis_points

def generate_trade_lessons(trade):
    """Generate lessons learned from a trade"""
    lessons = []
    
    if trade.profit_loss and trade.profit_loss > 0:
        lessons.append("Successful trade validates your analysis approach.")
        lessons.append("Document what worked well for future reference.")
    else:
        lessons.append("Review entry criteria - was setup truly valid?")
        lessons.append("Consider if stop-loss placement was appropriate.")
    
    if trade.avwap_context:
        lessons.append("Continue using AVWAP context in trade analysis.")
    
    return lessons

def generate_improvement_suggestions(trade):
    """Generate suggestions for improvement"""
    suggestions = []
    
    if trade.emotional_state and trade.emotional_state.lower() in ["impatient", "anxious"]:
        suggestions.append("Practice mindfulness exercises before trading.")
        suggestions.append("Wait for complete setup confirmation before entry.")
    
    if not trade.avwap_context:
        suggestions.append("Always document AVWAP context for each trade.")
    
    suggestions.append("Continue journaling to track patterns and progress.")
    
    return suggestions

def identify_weak_areas(quiz_results):
    """Identify areas where user needs improvement based on quiz history"""
    # This would analyze quiz answers to identify weak topics
    # For demo purposes, return sample weak areas
    weak_areas = ["Risk Management", "AVWAP Interpretation", "Options Greeks"]
    return weak_areas

def generate_targeted_questions(week_number, weak_areas):
    """Generate quiz questions targeting weak areas"""
    # Sample targeted questions based on weak areas
    questions = [
        {
            'question': 'What is the maximum loss in a bull call spread?',
            'options': {
                'A': 'Unlimited',
                'B': 'Net premium paid',
                'C': 'Strike price difference',
                'D': 'Premium received'
            },
            'correct_answer': 'B',
            'explanation': 'The maximum loss in a bull call spread is the net premium paid to establish the position.',
            'topic': 'Risk Management'
        },
        {
            'question': 'When should you anchor VWAP after earnings?',
            'options': {
                'A': 'Immediately at market open',
                'B': 'After the initial volatility settles',
                'C': 'At the earnings announcement time',
                'D': 'At the previous day close'
            },
            'correct_answer': 'C',
            'explanation': 'AVWAP should be anchored at significant events like earnings announcements to capture the new information flow.',
            'topic': 'AVWAP Interpretation'
        }
    ]
    return questions

def get_recommended_focus(progress, quiz_results, journal_entries):
    """Generate recommended focus areas based on user data"""
    recommendations = []
    
    if quiz_results:
        avg_score = sum(q.score for q in quiz_results) / len(quiz_results)
        if avg_score < 75:
            recommendations.append("Strengthen theoretical knowledge through additional study")
    
    if journal_entries:
        recent_losses = [e for e in journal_entries[-5:] if e.profit_loss and e.profit_loss < 0]
        if len(recent_losses) > 2:
            recommendations.append("Review risk management and trade selection criteria")
    
    if not recommendations:
        recommendations.append("Continue current learning path - you're doing well!")
    
    return recommendations

def get_next_milestones(current_week):
    """Get next learning milestones"""
    milestones = {
        1: "Complete basic technical analysis concepts",
        2: "Master options terminology and basic strategies",
        3: "Understand AVWAP fundamentals and applications",
        4: "Learn advanced options strategies and spreads",
        5: "Master advanced AVWAP techniques",
        6: "Develop solid risk management framework",
        7: "Understand complex options combinations",
        8: "Integrate AI tools into analysis workflow",
        9: "Develop strong trading psychology practices",
        10: "Master advanced AI applications",
        11: "Build and test personal trading system",
        12: "Achieve trading mastery and continuous improvement mindset"
    }
    
    next_milestones = []
    for week in range(current_week, min(current_week + 3, 13)):
        if week in milestones:
            next_milestones.append(f"Week {week}: {milestones[week]}")
    
    return next_milestones

def generate_study_plan(weaknesses):
    """Generate personalized study plan based on weaknesses"""
    study_plan = []
    
    for weakness in weaknesses:
        if "theoretical" in weakness.lower():
            study_plan.append("Dedicate 30 minutes daily to reviewing course materials")
            study_plan.append("Take practice quizzes to reinforce learning")
        elif "trade selection" in weakness.lower():
            study_plan.append("Study successful trade setups in detail")
            study_plan.append("Practice identifying high-probability patterns")
    
    if not study_plan:
        study_plan.append("Continue current study routine - maintain consistency")
    
    return study_plan

def get_trading_quote():
    """Get inspirational trading quote"""
    quotes = [
        "The market is a device for transferring money from the impatient to the patient. - Warren Buffett",
        "Only Price Pays - Brian Shannon",
        "The goal of a successful trader is to make the best trades. Money is secondary. - Alexander Elder",
        "Risk comes from not knowing what you're doing. - Warren Buffett",
        "In trading, the impossible happens about twice a year. - Henri M. Simoes"
    ]
    return random.choice(quotes)

def get_daily_tip(week):
    """Get daily trading tip based on current week"""
    tips = {
        1: "Focus on identifying clear trends before considering any trades.",
        2: "Always calculate your maximum risk before entering any options position.",
        3: "Use AVWAP as your north star - it provides objective price reference.",
        4: "Defined risk strategies help you sleep better at night.",
        5: "Multiple timeframe analysis prevents many trading mistakes.",
        6: "Never risk more than 1-2% of your account on a single trade.",
        7: "Complex strategies aren't always better - master the basics first.",
        8: "Let AI enhance your analysis, but never replace your judgment.",
        9: "Your emotional state affects your trading - monitor it closely.",
        10: "Backtest everything - what worked in the past may work again.",
        11: "A trading system is only as good as your discipline to follow it.",
        12: "Continuous learning is the key to long-term trading success."
    }
    return tips.get(week, "Stay disciplined and trust your process.")

def get_shannon_wisdom():
    """Get Brian Shannon wisdom"""
    wisdom = [
        "Price action is the ultimate truth in markets.",
        "AVWAP provides objective reference points in subjective markets.",
        "Multiple timeframe analysis prevents tunnel vision.",
        "Volume confirms price action - use both together.",
        "The best trades often feel uncomfortable at entry."
    ]
    return random.choice(wisdom)

def get_mindset_reminder():
    """Get trading mindset reminder"""
    reminders = [
        "Focus on the process, not individual trade outcomes.",
        "Every professional trader has losing trades - it's part of the business.",
        "Discipline and patience are your competitive advantages.",
        "The market will always be there - don't force trades.",
        "Your edge comes from consistent application of proven methods."
    ]
    return random.choice(reminders)

