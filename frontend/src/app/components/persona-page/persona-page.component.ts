import { Component, OnInit, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Persona } from '../../models/persona.model';
import { PersonaService } from '../../services/persona.service';

@Component({
  selector: 'app-persona-page',
  imports: [ReactiveFormsModule],
  templateUrl: './persona-page.component.html',
  styleUrl: './persona-page.component.css'
})
export class PersonaPageComponent implements OnInit {
  private readonly personaService = inject(PersonaService);
  private readonly fb = inject(FormBuilder);
  readonly personas = signal<Persona[]>([]);
  readonly loading = signal(false);
  readonly error = signal<string | null>(null);
  readonly success = signal<string | null>(null);
  readonly form = this.fb.nonNullable.group({
    docIdentidad: ['', Validators.required],
    nombre: ['', Validators.required],
    edad: [18, Validators.required],
    correo: ['', [Validators.required, Validators.email]]
  });
  ngOnInit(): void { this.cargar(); }
  cargar(): void {
    this.loading.set(true);
    this.personaService.listar().subscribe({
      next: (data: Persona[]) => { this.personas.set(data); this.loading.set(false); },
      error: (err: Error) => { this.error.set(err.message); this.loading.set(false); }
    });
  }
  guardar(): void {
    if (this.form.invalid) { this.form.markAllAsTouched(); return; }
    const data = this.form.getRawValue();
    this.personaService.crear(data).subscribe({
      next: () => { this.success.set('Persona registrada correctamente.'); this.form.reset({ docIdentidad: '', nombre: '', edad: 18, correo: '' }); this.cargar(); },
      error: (err: Error) => this.error.set(err.message)
    });
  }
  eliminar(doc: string): void {
    this.personaService.eliminar(doc).subscribe({
      next: () => this.cargar(),
      error: (err: Error) => this.error.set(err.message)
    });
  }
}


