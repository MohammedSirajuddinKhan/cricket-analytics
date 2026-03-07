"""
Local Server for Cricket Analytics Dashboard
Serves the dashboard with proper CORS headers for local file access
Similar to Node.js live-server but in Python
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path
import time
import threading
import socket
from datetime import datetime


class CORSRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler with CORS headers and better logging"""
    
    request_count = 0
    
    def end_headers(self):
        # Add CORS headers to allow local file access
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def log_message(self, format, *args):
        """Custom log message with timestamp and colors"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        status_code = args[1] if len(args) > 1 else ''
        
        # Color code based on status
        if '200' in str(status_code):
            status_icon = '✓'
        elif '304' in str(status_code):
            status_icon = '↻'
        elif '404' in str(status_code):
            status_icon = '✗'
        else:
            status_icon = '→'
        
        CORSRequestHandler.request_count += 1
        print(f"[{timestamp}] {status_icon} {format % args}")
    
    def do_GET(self):
        """Handle GET request"""
        # Redirect root to dashboard
        if self.path == '/':
            self.path = '/cricket_dashboard.html'
        return super().do_GET()


def find_available_port(start_port=8000, max_attempts=10):
    """
    Find an available port starting from start_port
    
    Args:
        start_port: Port to start searching from
        max_attempts: Maximum number of ports to try
        
    Returns:
        Available port number or None
    """
    for port in range(start_port, start_port + max_attempts):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', port))
                return port
        except OSError:
            continue
    return None


def start_server(port=8000, auto_find_port=True, open_browser_flag=True):
    """
    Start local HTTP server for dashboard (like Node.js live-server)
    
    Args:
        port: Preferred port number (default: 8000)
        auto_find_port: Automatically find available port if preferred is taken
        open_browser_flag: Open browser automatically
    """
    # Change to outputs directory
    outputs_dir = Path(__file__).parent / "outputs"
    
    if not outputs_dir.exists():
        print("\n❌ Error: outputs/ directory not found!")
        print("   Run 'python main.py --all' first to generate data.\n")
        sys.exit(1)
    
    os.chdir(outputs_dir)
    
    # Check if dashboard exists
    dashboard_file = outputs_dir / "cricket_dashboard.html"
    if not dashboard_file.exists():
        print("\n❌ Error: cricket_dashboard.html not found!")
        print("   Run 'python main.py --all' first to generate the dashboard.\n")
        sys.exit(1)
    
    # Find available port
    if auto_find_port:
        available_port = find_available_port(port)
        if available_port is None:
            print(f"\n❌ Error: Could not find available port in range {port}-{port+10}")
            sys.exit(1)
        
        if available_port != port:
            print(f"\n⚠️  Port {port} in use, using port {available_port} instead")
        
        port = available_port
    
    # Try to start server
    try:
        # Allow port reuse
        socketserver.TCPServer.allow_reuse_address = True
        
        with socketserver.TCPServer(("", port), CORSRequestHandler) as httpd:
            url = f"http://localhost:{port}/"
            dashboard_url = f"http://localhost:{port}/cricket_dashboard.html"
            
            print("\n" + "=" * 70)
            print("🏏 CRICKET ANALYTICS DASHBOARD SERVER")
            print("=" * 70)
            print(f"✅ Server running successfully!")
            print(f"📍 Serving from: {outputs_dir}")
            print(f"🌐 Dashboard URL: {dashboard_url}")
            print(f"🔌 Port: {port}")
            print(f"📊 Files available:")
            print(f"   • cricket_dashboard.html (main dashboard)")
            print(f"   • players.csv, predictions.csv, dream_team.csv")
            print(f"   • All visualization images")
            
            if open_browser_flag:
                print("\n💡 Opening dashboard in your browser...")
            
            print("\n⚠️  Press Ctrl+C to stop the server")
            print("=" * 70 + "\n")
            
            # Open browser after a short delay
            if open_browser_flag:
                def open_browser():
                    time.sleep(1.5)
                    try:
                        webbrowser.open(dashboard_url, new=2)
                        print(f"✓ Dashboard opened in browser at {dashboard_url}\n")
                    except Exception as e:
                        print(f"⚠️  Could not auto-open browser: {e}")
                        print(f"   Please manually open: {dashboard_url}\n")
                
                thread = threading.Thread(target=open_browser)
                thread.daemon = True
                thread.start()
            
            # Serve forever
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\n\n" + "=" * 70)
                print("🛑 Server stopped by user")
                print(f"📈 Total requests served: {CORSRequestHandler.request_count}")
                print("=" * 70 + "\n")
                sys.exit(0)
            
    except OSError as e:
        if "Address already in use" in str(e) or "10048" in str(e):
            print(f"\n❌ Error: Port {port} is already in use!")
            print(f"\n💡 Try one of these solutions:")
            print(f"  1. Use auto-find: python serve_dashboard.py (auto-finds available port)")
            print(f"  2. Use custom port: python serve_dashboard.py --port 8080")
            print(f"  3. Kill the process using port {port}\n")
            sys.exit(1)
        else:
            print(f"\n❌ Server error: {e}\n")
            raise


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="🏏 Cricket Analytics Dashboard Server (Python HTTP Server)\nSimilar to Node.js live-server - serves your dashboard locally",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Start server (auto-finds available port if 8000 is taken)
  python serve_dashboard.py
  
  # Use specific port
  python serve_dashboard.py --port 8080
  
  # Don't auto-open browser
  python serve_dashboard.py --no-open
  
  # Use specific port without auto-find
  python serve_dashboard.py --port 8000 --no-auto-port
  
Features:
  ✓ Automatic port detection (like Node.js live-server)
  ✓ CORS headers for local development
  ✓ Auto-opens in browser
  ✓ Request logging with timestamps
  ✓ Serves all dashboard files (HTML, CSV, images)
        """
    )
    
    parser.add_argument('--port', type=int, default=8000,
                       help='Preferred port number (default: 8000)')
    parser.add_argument('--no-auto-port', action='store_true',
                       help='Disable automatic port finding (fail if port in use)')
    parser.add_argument('--no-open', action='store_true',
                       help='Do not auto-open browser')
    
    args = parser.parse_args()
    
    start_server(
        port=args.port, 
        auto_find_port=not args.no_auto_port,
        open_browser_flag=not args.no_open
    )


if __name__ == "__main__":
    main()
