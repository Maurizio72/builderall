 /* QR FINTO del cliente inventato (N-07): cambia ogni volta, la Cassa vera non lo conosce. */
 if(p==='site-qr'){const e=await kvG('sim_t_'+b.token);if(!e)return J({error:'SESSION_EXPIRED'},409);return (await kvG('sim_m_'+e))==='1'?J({member:true,code:crypto.randomUUID(),seconds:150}):J({member:false});}
