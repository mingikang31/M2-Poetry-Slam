import { useState, useEffect } from 'react';
import avatar from './assets/avatar.png';
import './interactive_poem.css';

export default function InteractivePoem() {

    // State variables for managing poem generation and user interaction
    const [poem, setPoem] = useState("");
    const [analysis, setAnalysis] = useState(null);
    const [options, setOptions] = useState([]);
    const [userInput, setUserInput] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    const [sessionStarted, setSessionStarted] = useState(false);
    const [waitingForContext, setWaitingForContext] = useState(false);
    const [lastSelectedOption, setLastSelectedOption] = useState("");
    const [isSpeaking, setIsSpeaking] = useState(false);

    // API endpoint for backend communication (api.py)
    const API_URL = "http://localhost:5001/api";


    // Useeffect for stopping text to speech when component unmounts 
    useEffect(() => {
        return () => {
            window.speechSynthesis.cancel();
        }
    }, []);

    // Function to handle text-to-speech
    const handleTextToSpeech = () => {
        if (!poem) { // No poem to speak
            return;
        } else if (isSpeaking) { // Stop speaking if already speaking
            window.speechSynthesis.cancel();
            setIsSpeaking(false);
        } else { // Start speaking the poem 
            const speechUtterance = new SpeechSynthesisUtterance(poem);
            speechUtterance.onend = () => setIsSpeaking(false);
            window.speechSynthesis.speak(speechUtterance);
            setIsSpeaking(true);
        }
    };

    // Function to start poem generation 
    const startSession = async () => {
        if (!userInput) { // No user input provided return empty
            return;
        } else {
            setLoading(true);
            setError(null);

            // Send user input to backend by using fetch API 
            try {
                const response = await fetch(`${API_URL}/start_session`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ user_start: userInput })
                });
                const data = await response.json();

                // Update state variables based on backend response
                setPoem(data.current_poem);
                setAnalysis(data.analysis);
                setSessionStarted(true);
                setUserInput("");

                // Generate continuation options for next line 
                generateContinuationOptions(userInput);
            } catch (err) {
                console.log('Error:', err);
                setError('Failed to start session. Please try again.');
            } finally {
                setLoading(false);
            }
        }
    };

    // Function to generate continuation options for the poem
    const generateContinuationOptions = async (context) => {
        setLoading(true);
        setError(null);
        
        // Send context to backend to get continuation options by using fetch API
        try {
            const response = await fetch(`${API_URL}/generate_options`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ user_input: context })
            });
            const data = await response.json();

            // Update state variable with received options
            setOptions(data.options || []);
        } catch (err) {
            console.log('Error:', err);
            setError('Failed to generate options. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    // Function to handle options selected by use and update poem 
    const handleOptionSelect = async (option) => {
        setLoading(true);
        
        // Update poem with selected option 
        try {
            const response = await fetch(`${API_URL}/update_poem`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: option })
            });
            const data = await response.json();

            // Update state variables based on backend response
            setPoem(data.current_poem);
            setAnalysis(data.analysis);
            setLastSelectedOption(option);

            setOptions([]); // Clear options after selection
            setWaitingForContext(true);
        } catch (err) {
            console.log('Error:', err);
            setError('Failed to update poem. Please try again.');
        } finally {
            setLoading(false);
        }
    };


    // Function to handle use input change 
    const handleUserInputChange = async () => {
        setLoading(true);

        // Generate new continuation options based on updated user input
        try {
            let nextContext = lastSelectedOption;

            // If user provided new input, append it to last selected option
            if (userInput) {
                const response = await fetch(`${API_URL}/update_poem`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text: userInput })
                });
                const data = await response.json();
                
                // Update state variables based on backend response
                setPoem(data.current_poem);
                setAnalysis(data.analysis);
                nextContext = userInput;
            }

            // Reset UI States 
            setUserInput("");
            setWaitingForContext(false);

            // Wait a moment for generating next set of continuation options 
            await generateContinuationOptions(nextContext);
        } catch (err) {
            console.log('Error:', err);
            setError('Failed to update poem. Please try again.');
        } finally {
            setLoading(false);
        }
    };


    // Function to reset poem generation session for a new poem
    const resetSession = async () => {
        // Reset backend interactive poet session 
        try {
            await fetch(`${API_URL}/reset`);

            // Reset all state variables to initial values
            setPoem("");
            setAnalysis(null);
            setOptions([]);
            setUserInput("");
            setSessionStarted(false);
            setLoading(false);
            setError(null);
            setWaitingForContext(false);
            setError(null);
            setLastSelectedOption("");
        } catch (err) {
            console.log('Error:', err);
            setError('Failed to reset session. Please try again.');
        }
    }; 

    // Function to handle user input choice for generated continuation options 
    const handleUserInputSubmit = () => {
        if (!sessionStarted) {
            startSession();
            return;
        } else if (waitingForContext) {
            handleUserInputChange();
            return;
        }

        // Selection mode for generated options
        const choice = userInput.trim().toLowerCase();
        if (choice === "exit") { // Exit the session if 'exit' is entered 
            resetSession();
            return;
        }

        // Check if user input matches any generated options
        const num = parseInt(choice);
        if (!isNaN(num) && num >= 1 && num <= options.length) {
            handleOptionSelect(options[num - 1]);
        } else {
            setError('Invalid input. Please enter a valid option number or "exit" to reset.');
        }
    }; 


    return (
        <div className="interactive-poem-container"> 
            <h1> Poetic Weave </h1>

            {/* Poet Avatar Image */}
            <div className="poet-avatar">
                <img src={avatar} alt="Poet Avatar" />
            </div>

            
            {/* Error Message if present */}
            {error && <div className="error-message">{error}</div>}


            {/* Displaying Poem */}
            <div className="poem-display">
                <pre>{poem || "Your poem will appear here..."}</pre>
            </div>

            {/* Text to Speech Button */}
            <div className="tts-button-container">
                <button className="tts-button" onClick={handleTextToSpeech}>
                    {isSpeaking ? "Stop Reading" : "Read Poem!"}
                </button>
            </div>

            
            {/* Analysis Display */}
            {analysis && (
                <div className="analysis-display">
                    <h3>Poem Analysis:</h3>
                    <div>
                        <strong>Tone:</strong> {analysis.tone ? (
                            <span>{analysis.tone.label} ({analysis.tone.score.toFixed(2)})</span>
                        ) : 'N/A'}
                    </div>
                    <div>
                        <strong>Mood:</strong> {analysis.mood ? (
                            <span>{analysis.mood.label} ({analysis.mood.score.toFixed(2)})</span>
                        ) : 'N/A'}
                    </div>
                </div>
            )}

            {/* Interactive Area */}
            <div className="interactive-area">
                {/* Starting Poem Generation Session */}
                {!sessionStarted ? (
                    <div className="start-session">
                        <input
                            type="text"
                            placeholder="Enter a theme or first line for your poem..."
                            value={userInput}
                            onChange={(e) => setUserInput(e.target.value)}
                            disabled={loading}
                        />
                        <button onClick={startSession} disabled={loading || !userInput}>
                            {loading ? "Starting..." : "Start Poem"}
                        </button>
                    </div>
                // Continuing Poem Generation Session
                ) : (
                    <>
                        {/* Displaying Continuation Options */}
                        {!waitingForContext && options.length > 0 && (
                            <div className="options-display">
                                <h3>Choose the next line for your poem:</h3>
                                {options.map((option, index) => (
                                    // Added onClick to allow clicking options directly
                                    <div 
                                        key={index} 
                                        className="option-item" 
                                        onClick={() => handleOptionSelect(option)}
                                        style={{cursor: 'pointer'}}
                                    >
                                        <strong>{index + 1}.</strong> {option}
                                    </div>
                                ))}

                                <p>Select an option or enter a number: </p>
                                <input
                                    type="text"
                                    placeholder="Enter option number or 'exit' to reset..."
                                    value={userInput}
                                    onChange={(e) => setUserInput(e.target.value)}
                                    disabled={loading}
                                />
                                <button onClick={handleUserInputSubmit} disabled={loading || !userInput}>
                                    {loading ? "Processing..." : "Submit"}
                                </button>
                            </div>
                            
                        )}
                    
                        {/* Waiting for User Context Input */}
                        {waitingForContext && (
                            <div className="context-input">
                                <h3> Add your own line to continue the poem (optional): </h3>
                                
                                <input
                                    type="text"
                                    placeholder="Enter your line or leave blank to use last option..."
                                    value={userInput}
                                    onChange={(e) => setUserInput(e.target.value)}
                                    disabled={loading}
                                />
                                <button onClick={handleUserInputSubmit} disabled={loading}>
                                    {loading ? "Processing..." : "Continue"}
                                </button>
                            </div>
                        )}
                    </>
                )}

                {/* Reset Session Button */}
                <div className="reset-session">
                    <button onClick={resetSession} disabled={loading}>
                        Reset Session
                    </button>
                </div>

            </div>
        </div>
    );

}