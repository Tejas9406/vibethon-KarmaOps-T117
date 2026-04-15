import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "NeuralPath — AI/ML Learning Platform",
  description:
    "Master Artificial Intelligence and Machine Learning through structured modules, interactive quizzes, mini-games, and real-world simulations.",
  keywords: "machine learning, artificial intelligence, learn ML, AI education, neural networks",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
      </head>
      <body className="antialiased">{children}</body>
    </html>
  );
}
