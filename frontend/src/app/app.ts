import { Component } from '@angular/core';

import { PersonaPageComponent } from './components/persona-page/persona-page.component';

@Component({
  selector: 'app-root',
  imports: [PersonaPageComponent],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {}

