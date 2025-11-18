
import Logo from '../assets/logo.png'
import WESEELogo from '../assets/wesee logo.jpg'
import '../Css/Topbar.css'

const Topbar = () => {
    return (
        <div className='topbar'>
            <div className='topbar-content'>
                <div className="left-content">
                    <img src={Logo} alt="logo" className="logo" />
                    <h1 className='app-title'>Object Detection App</h1>
                </div>
                <img src={WESEELogo} alt="WESEE logo" className="wesee-logo" />
            </div>


        </div>
    )
}

export default Topbar
