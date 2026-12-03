import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { environment } from '../../environments/environment';
import { Product } from './models';

export interface ChatHistory {
  role: 'user' | 'assistant';
  content: string;
}

export interface SupportResponse {
  answer: string;
  products: Product[];
  needs_manager: boolean;
  comparison?: boolean;
  suggestions?: {
    label: string;
    prompt: string;
  }[];
  mode: 'ai' | 'local' | 'fallback';
  manager: {
    phone: string;
    hours: string;
    available_channel: string;
  };
}

@Injectable({ providedIn: 'root' })
export class SupportService {
  private http = inject(HttpClient);

  chat(
    message: string,
    language: 'en' | 'ru',
    carId: number | null,
    history: ChatHistory[]
  ): Observable<SupportResponse> {
    return this.http.post<SupportResponse>(
      `${environment.apiUrl}/support/chat/`,
      {
        message,
        language,
        car_id: carId,
        history: history.slice(-6).map(item => ({
          role: item.role,
          content: item.content.slice(0, 2000)
        }))
      }
    );
  }
}
