<?php

use App\Http\Controllers\NoteController;
use Illuminate\Support\Facades\Route;

Route::get('/', [NoteController::class, 'home'])->name('home');
Route::get('/notlar', [NoteController::class, 'list'])->name('notes');
