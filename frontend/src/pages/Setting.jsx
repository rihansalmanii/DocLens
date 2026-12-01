import React from 'react'
import { useAuth } from '../contexts/AuthContext'

import { FaArrowLeftLong } from "react-icons/fa6";
import { useNavigate } from 'react-router-dom';


const Setting = () => {

    const navigate = useNavigate()

    const { user } = useAuth()

  return (
    <div className='my-6 mx-6'>
        <div className='flex items-center gap-2 hover:text-white/80 cursor-pointer text-white'
        onClick={() => navigate(-1)}>
            <span className='text-lg  p-2'>
            <FaArrowLeftLong />
        </span>
        <p className=' text-2xl font-semibold'>General Settings</p>
        </div>
        <div className='h-0.5 bg-[#828282] my-2'></div>

        <div className='py-4'>
            <div className='flex items-center justify-between px-2'>
                <div className='flex flex-col text-sm'>
                    <p className='text-white text-md'>Delete all the Chats</p>
                    <p className='text-[#b0b0b0]  text-xs'>this will delete all you chats or conversations</p>
                </div>
                <button className='bg-[#222629] text-[#fa5e55] text-sm px-5 py-1.5 rounded-lg  tracking-wide border cursor-pointer border-[#6b6b6b]'>Delete</button>
            </div>
        </div>
    </div>
  )
}

export default Setting