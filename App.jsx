import { useState } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs.jsx'
import TradingDashboard from './components/TradingDashboard.jsx'
import { 
  TrendingUp, 
  Brain, 
  Target, 
  BookOpen, 
  BarChart3, 
  Users, 
  Award,
  ChevronRight,
  Play,
  Calendar,
  Clock,
  CheckCircle,
  Star
} from 'lucide-react'
import './App.css'

// Navigation Component
const Navigation = () => {
  return (
    <nav className="bg-white/95 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-8 w-8 text-blue-600" />
              <span className="text-xl font-bold text-gray-900">TradingMaster AI</span>
            </div>
          </div>
          <div className="hidden md:flex items-center space-x-8">
            <a href="#curriculum" className="text-gray-700 hover:text-blue-600 transition-colors">Curriculum</a>
            <a href="#features" className="text-gray-700 hover:text-blue-600 transition-colors">Features</a>
            <a href="/dashboard" className="text-gray-700 hover:text-blue-600 transition-colors">Dashboard</a>
            <Button className="bg-blue-600 hover:bg-blue-700">Get Started</Button>
          </div>
        </div>
      </div>
    </nav>
  )
}

// Hero Section Component
const HeroSection = () => {
  return (
    <section className="relative bg-gradient-to-br from-blue-50 via-white to-purple-50 py-20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
          >
            <Badge className="mb-4 bg-blue-100 text-blue-800 hover:bg-blue-200">
              Based on Brian Shannon's Technical Analysis
            </Badge>
            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
              AI-Powered Options Trading
              <span className="text-blue-600 block">Apprenticeship Program</span>
            </h1>
            <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
              Transform into a top 1% options trader with our comprehensive 12-week program. 
              Master Brian Shannon's AVWAP methodology, leverage AI tools, and develop unshakeable trading psychology.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button size="lg" className="bg-blue-600 hover:bg-blue-700 text-lg px-8 py-3">
                <Play className="w-5 h-5 mr-2" />
                Start Your Journey
              </Button>
              <Button variant="outline" size="lg" className="text-lg px-8 py-3">
                View Curriculum
              </Button>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  )
}

// Features Section Component
const FeaturesSection = () => {
  const features = [
    {
      icon: <Brain className="w-8 h-8" />,
      title: "AI-Enhanced Analysis",
      description: "Leverage cutting-edge AI tools for market scanning, pattern recognition, and trade optimization."
    },
    {
      icon: <Target className="w-8 h-8" />,
      title: "Brian Shannon's AVWAP",
      description: "Master the Anchored VWAP methodology from the pioneer himself for precise entry and exit points."
    },
    {
      icon: <BookOpen className="w-8 h-8" />,
      title: "12-Week Curriculum",
      description: "Comprehensive structured learning path from basics to advanced options strategies."
    },
    {
      icon: <BarChart3 className="w-8 h-8" />,
      title: "Performance Tracking",
      description: "Advanced dashboards and analytics to monitor your progress and optimize performance."
    },
    {
      icon: <Users className="w-8 h-8" />,
      title: "AI Mentorship",
      description: "Personalized AI-powered coaching and feedback to accelerate your learning curve."
    },
    {
      icon: <Award className="w-8 h-8" />,
      title: "Top 1% Mastery",
      description: "Designed to push you to elite trader status with demanding, results-driven methodology."
    }
  ]

  return (
    <section id="features" className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            Why This Program is Different
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            The first-of-its-kind AI-powered trading apprenticeship that combines proven technical analysis 
            with cutting-edge technology and psychological mastery.
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: index * 0.1 }}
            >
              <Card className="h-full hover:shadow-lg transition-shadow duration-300">
                <CardHeader>
                  <div className="text-blue-600 mb-4">
                    {feature.icon}
                  </div>
                  <CardTitle className="text-xl">{feature.title}</CardTitle>
                </CardHeader>
                <CardContent>
                  <CardDescription className="text-gray-600">
                    {feature.description}
                  </CardDescription>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}

// Curriculum Overview Component
const CurriculumSection = () => {
  const weeks = [
    { week: 1, title: "Foundations of Technical Analysis", focus: "Market Structure & Brian Shannon's Philosophy" },
    { week: 2, title: "Introduction to Options", focus: "Basic Strategies & Terminology" },
    { week: 3, title: "Anchored VWAP Fundamentals", focus: "AVWAP Theory & Application" },
    { week: 4, title: "Advanced Options Strategies", focus: "Spreads & Risk Management" },
    { week: 5, title: "AVWAP Advanced Applications", focus: "Multi-Timeframe Analysis" },
    { week: 6, title: "Risk Management & Position Sizing", focus: "Capital Preservation" },
    { week: 7, title: "Options Combinations", focus: "Complex Strategies" },
    { week: 8, title: "AI-Powered Market Scanning", focus: "Technology Integration" },
    { week: 9, title: "Trading Psychology & Journaling", focus: "Mental Mastery" },
    { week: 10, title: "Advanced AI Tools", focus: "Predictive Analytics" },
    { week: 11, title: "Building Your Trading System", focus: "Backtesting & Optimization" },
    { week: 12, title: "Continuous Improvement", focus: "Professional Mastery" }
  ]

  return (
    <section id="curriculum" className="py-20 bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            12-Week Curriculum Overview
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            A meticulously designed progression from foundational concepts to advanced mastery, 
            integrating Brian Shannon's methodology with AI-powered tools.
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {weeks.map((item, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5, delay: index * 0.05 }}
            >
              <Card className="hover:shadow-lg transition-all duration-300 hover:scale-105">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between">
                    <Badge variant="secondary" className="text-sm">
                      Week {item.week}
                    </Badge>
                    <ChevronRight className="w-4 h-4 text-gray-400" />
                  </div>
                  <CardTitle className="text-lg leading-tight">
                    {item.title}
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <CardDescription className="text-gray-600">
                    {item.focus}
                  </CardDescription>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}

// Dashboard Preview Component
const DashboardSection = () => {
  return (
    <section id="dashboard" className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            Your Trading Command Center
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Advanced analytics, AI insights, and performance tracking all in one comprehensive dashboard.
          </p>
        </div>
        
        <Tabs defaultValue="progress" className="w-full">
          <TabsList className="grid w-full grid-cols-4 mb-8">
            <TabsTrigger value="progress">Progress</TabsTrigger>
            <TabsTrigger value="performance">Performance</TabsTrigger>
            <TabsTrigger value="ai-insights">AI Insights</TabsTrigger>
            <TabsTrigger value="journal">Journal</TabsTrigger>
          </TabsList>
          
          <TabsContent value="progress" className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <Card>
                <CardHeader className="pb-3">
                  <CardTitle className="text-lg flex items-center">
                    <Calendar className="w-5 h-5 mr-2 text-blue-600" />
                    Current Week
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold text-blue-600 mb-2">Week 5</div>
                  <p className="text-gray-600 mb-4">AVWAP Advanced Applications</p>
                  <Progress value={75} className="mb-2" />
                  <p className="text-sm text-gray-500">75% Complete</p>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader className="pb-3">
                  <CardTitle className="text-lg flex items-center">
                    <CheckCircle className="w-5 h-5 mr-2 text-green-600" />
                    Completed Quizzes
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold text-green-600 mb-2">28/35</div>
                  <p className="text-gray-600 mb-4">Daily Assessments</p>
                  <div className="flex items-center">
                    <Star className="w-4 h-4 text-yellow-500 mr-1" />
                    <span className="text-sm text-gray-600">Average Score: 87%</span>
                  </div>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader className="pb-3">
                  <CardTitle className="text-lg flex items-center">
                    <Clock className="w-5 h-5 mr-2 text-purple-600" />
                    Study Time
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold text-purple-600 mb-2">42h</div>
                  <p className="text-gray-600 mb-4">This Week</p>
                  <p className="text-sm text-gray-500">+15% vs last week</p>
                </CardContent>
              </Card>
            </div>
          </TabsContent>
          
          <TabsContent value="performance">
            <Card>
              <CardHeader>
                <CardTitle>Trading Performance Metrics</CardTitle>
                <CardDescription>Your simulated trading results and key statistics</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                  <div className="text-center">
                    <div className="text-2xl font-bold text-green-600">+12.5%</div>
                    <p className="text-sm text-gray-600">Total Return</p>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-blue-600">68%</div>
                    <p className="text-sm text-gray-600">Win Rate</p>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-purple-600">1.8</div>
                    <p className="text-sm text-gray-600">Profit Factor</p>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-orange-600">-3.2%</div>
                    <p className="text-sm text-gray-600">Max Drawdown</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </TabsContent>
          
          <TabsContent value="ai-insights">
            <Card>
              <CardHeader>
                <CardTitle>AI-Generated Insights</CardTitle>
                <CardDescription>Personalized recommendations based on your trading patterns</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div className="p-4 bg-blue-50 rounded-lg border-l-4 border-blue-500">
                    <h4 className="font-semibold text-blue-900">Pattern Recognition Alert</h4>
                    <p className="text-blue-800">Your AVWAP entries show 85% accuracy when combined with volume confirmation.</p>
                  </div>
                  <div className="p-4 bg-green-50 rounded-lg border-l-4 border-green-500">
                    <h4 className="font-semibold text-green-900">Risk Management Strength</h4>
                    <p className="text-green-800">Excellent adherence to position sizing rules. Keep maintaining 1% risk per trade.</p>
                  </div>
                  <div className="p-4 bg-yellow-50 rounded-lg border-l-4 border-yellow-500">
                    <h4 className="font-semibold text-yellow-900">Improvement Opportunity</h4>
                    <p className="text-yellow-800">Consider extending profit targets on trending setups for better R:R ratios.</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </TabsContent>
          
          <TabsContent value="journal">
            <Card>
              <CardHeader>
                <CardTitle>Trading Journal Highlights</CardTitle>
                <CardDescription>Recent entries and psychological insights</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div className="border-l-4 border-gray-300 pl-4">
                    <div className="flex justify-between items-start mb-2">
                      <h4 className="font-semibold">AAPL Long Call - Aug 23</h4>
                      <Badge variant="outline" className="text-green-600">+$450</Badge>
                    </div>
                    <p className="text-gray-600 text-sm mb-2">
                      Perfect AVWAP bounce setup. Maintained discipline despite early volatility. 
                      Emotional state: Confident but controlled.
                    </p>
                    <p className="text-xs text-gray-500">Lesson: Trust the setup when all criteria align.</p>
                  </div>
                  <div className="border-l-4 border-gray-300 pl-4">
                    <div className="flex justify-between items-start mb-2">
                      <h4 className="font-semibold">TSLA Bear Put Spread - Aug 22</h4>
                      <Badge variant="outline" className="text-red-600">-$200</Badge>
                    </div>
                    <p className="text-gray-600 text-sm mb-2">
                      Entered too early without proper AVWAP confirmation. 
                      Emotional state: Impatient, FOMO-driven.
                    </p>
                    <p className="text-xs text-gray-500">Lesson: Wait for complete setup confirmation.</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </section>
  )
}

// Main App Component
function App() {
  return (
    <Router>
      <Routes>
        <Route path="/dashboard" element={<TradingDashboard />} />
        <Route path="/" element={
          <div className="min-h-screen bg-white">
            <Navigation />
            <main>
              <HeroSection />
              <FeaturesSection />
              <CurriculumSection />
              <DashboardSection />
            </main>
            <footer className="bg-gray-900 text-white py-12">
              <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="text-center">
                  <div className="flex items-center justify-center space-x-2 mb-4">
                    <TrendingUp className="h-8 w-8 text-blue-400" />
                    <span className="text-2xl font-bold">TradingMaster AI</span>
                  </div>
                  <p className="text-gray-400 mb-4">
                    The first-of-its-kind AI-powered options trading apprenticeship program
                  </p>
                  <p className="text-sm text-gray-500">
                    © 2025 TradingMaster AI. Built with precision for trading excellence.
                  </p>
                </div>
              </div>
            </footer>
          </div>
        } />
      </Routes>
    </Router>
  )
}

export default App

