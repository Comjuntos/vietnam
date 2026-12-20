export default function VietAssist({lang = "pt"}: {lang?: "pt"|"vi"|"en"|"es"}) {
  return <iframe title="Việt Assist" id="viet-assist"
    src={"/viet-assist/index.html?embed=1&lang=" + lang}
    allow="microphone self; geolocation self; clipboard-write self; web-share self"
    loading="lazy"
    style={{display:"block",width:"100%",maxWidth:1160,height:"88svh",minHeight:520,maxHeight:980,margin:"24px auto",border:0,borderRadius:14,scrollMarginTop:100}} />;
}
