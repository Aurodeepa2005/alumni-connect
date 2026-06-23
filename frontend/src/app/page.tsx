import api from "@/lib/api";

export default function Home() {

  const test = async () =>{
    const msg =  await api.get('/users/')
    console.log(msg.data)
  }
 
  test()
  return (
    <h1 className="w-full text-center">Alumni-Connect</h1>
  );
}
