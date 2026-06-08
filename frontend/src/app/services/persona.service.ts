import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable, catchError, throwError } from 'rxjs';

import { environment } from '../../environments/environment';
import { Persona, PersonaCreate, PersonaUpdate } from '../models/persona.model';

@Injectable({
  providedIn: 'root'
})
export class PersonaService {
  private readonly http = inject(HttpClient);
  private readonly apiUrl = environment.apiUrl + '/personas';

  listar(): Observable<Persona[]> {
    return this.http.get<Persona[]>(this.apiUrl + '/').pipe(catchError(this.handleError));
  }

  crear(persona: PersonaCreate): Observable<Persona> {
    return this.http.post<Persona>(this.apiUrl + '/', persona).pipe(catchError(this.handleError));
  }

  actualizar(docIdentidad: string, persona: PersonaUpdate): Observable<Persona> {
    return this.http.put<Persona>(this.apiUrl + '/' + docIdentidad, persona).pipe(catchError(this.handleError));
  }

  eliminar(docIdentidad: string): Observable<{ message: string }> {
    return this.http.delete<{ message: string }>(this.apiUrl + '/' + docIdentidad).pipe(catchError(this.handleError));
  }

  private handleError(error: HttpErrorResponse): Observable<never> {
    const message = error.error?.detail ?? error.error?.message ?? error.message ?? 'Ocurrio un error inesperado';
    return throwError(() => new Error(message));
  }
}



