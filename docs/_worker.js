export default {async fetch(request,env){
 const u=new URL(request.url);
 if(/^\/(ui|predict|health|openapi\.json|docs)(\/|$)/.test(u.pathname)){
 if(!env.API_ORIGIN)return new Response("API_ORIGIN 尚未設定",{status:503});
 const upstream=new URL(env.API_ORIGIN);
 if(upstream.protocol!=="https:")return new Response("HTTPS required",{status:503});
 u.hostname=upstream.hostname; u.protocol="https:"; u.port="";
 const h=new Headers(request.headers);h.delete("cookie");h.delete("authorization");
 return fetch(new Request(u.toString(),{method:request.method,headers:h,body:request.body,redirect:"manual"}))
 }
 return env.ASSETS.fetch(request)
}}
