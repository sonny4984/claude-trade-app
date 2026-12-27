import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";
import "./styles.css";

/** 화면이 멈춰도 흰 화면 대신 다시 열 수 있게 한다 */
class Guard extends React.Component {
  state = { broken: false };
  static getDerivedStateFromError() { return { broken: true }; }
  render() {
    if (!this.state.broken) return this.props.children;
    return (
      <main>
        <p className="note bad" role="alert">화면에 문제가 생겼습니다. 저장한 기록은 그대로 있습니다.</p>
        <button className="wide main" onClick={() => location.reload()}>앱 다시 열기</button>
      </main>
    );
  }
}

ReactDOM.createRoot(document.getElementById("root")).render(<Guard><App /></Guard>);
