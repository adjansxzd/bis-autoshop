import { Subscription } from 'rxjs';
import { AuthService } from '../../core/auth.service';
import { PartPhoto } from '../../shared/part-photo';
import { KztPipe } from '../../shared/t.pipe';
import {
  Component,
  effect,
  untracked,
  DestroyRef,
  inject,
  signal,
  computed,
  ElementRef,
  ViewChild
} from '@angular/core';

import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';

import {
  SupportService,
  SupportResponse,
  ChatHistory
} from '../../core/support.service';

import { I18nService } from '../../core/i18n.service';
import { GarageService } from '../../core/garage.service';

interface Message extends ChatHistory {
  response?: SupportResponse;
  feedback?: 'up' | 'down';
}

@Component({
  selector: 'app-support-chat',
  standalone: true,
  imports: [FormsModule, RouterLink, PartPhoto, KztPipe],
  templateUrl: './support-chat.html',
  styleUrl: './support-chat.scss'
})
export class SupportChat {
  private support = inject(SupportService);
  private auth = inject(AuthService);
  private destroyRef = inject(DestroyRef);
  private activeRequest?: Subscription;
  private chatSession = this.auth.sessionVersion();
  private i18n = inject(I18nService);
  readonly garage = inject(GarageService);

  @ViewChild('messagesArea')
  messagesArea?: ElementRef<HTMLElement>;

  readonly opened = signal(false);
  readonly expanded = signal(false);
  readonly loading = signal(false);
  readonly messages = signal<Message[]>([]);
  readonly managerVisible = signal(false);

  readonly ru = computed(
    () => this.i18n.lang() === 'ru'
  );

  readonly actions = computed(() => [
    {
      icon: '🚘',
      title: this.tr('Подбор запчастей', 'Find compatible parts'),
      prompt: this.tr(
        'Помоги подобрать запчасти для моего автомобиля',
        'Help me find parts for my car'
      )
    },
    {
      icon: '⌕',
      title: this.tr('Поиск товаров', 'Find a product'),
      prompt: this.tr(
        'Помоги найти нужный товар',
        'Help me find a product'
      )
    },
    {
      icon: '⇄',
      title: this.tr('Сравнение товаров', 'Compare products'),
      prompt: this.tr(
        'Помоги сравнить товары',
        'Help me compare products'
      )
    },
    {
      icon: '▣',
      title: this.tr('Мои заказы', 'My orders'),
      prompt: this.tr(
        'Как проверить статус заказа?',
        'How can I check my order status?'
      )
    },
    {
      icon: '↗',
      title: this.tr('Доставка и оплата', 'Delivery & payment'),
      prompt: this.tr(
        'Расскажи об условиях доставки',
        'Tell me about delivery'
      )
    },
    {
      icon: '☏',
      title: this.tr('Менеджер', 'Contact manager'),
      prompt: this.tr(
        'Хочу поговорить с менеджером',
        'I want to contact a manager'
      )
    }
  ]);

  draft = '';

  constructor() {
    effect(() => {
      const session = this.auth.sessionVersion();

      if (session !== this.chatSession) {
        untracked(() => this.resetSession());
      }
    });

    this.destroyRef.onDestroy(() => {
      this.activeRequest?.unsubscribe();
    });
  }

  private resetSession(): void {
    this.activeRequest?.unsubscribe();
    this.activeRequest = undefined;
    this.chatSession = this.auth.sessionVersion();
    this.messages.set([]);
    this.managerVisible.set(false);
    this.loading.set(false);
    this.draft = '';
  }

  tr(ru: string, en: string): string {
    return this.ru() ? ru : en;
  }

  toggle(): void {
    this.opened.update(v => !v);
    this.scrollBottom();
  }

  newChat(): void {
    if (this.loading()) return;

    this.messages.set([]);
    this.managerVisible.set(false);
    this.draft = '';
  }

  send(value = this.draft): void {
    if (this.chatSession !== this.auth.sessionVersion()) {
      this.resetSession();
      return;
    }

    const session = this.chatSession;
    const message = value.trim();

    if (!message || message.length > 2000 || this.loading()) {
      return;
    }

    const history = this.messages().map(m => ({
      role: m.role,
      content: m.content
    }));

    this.messages.update(list => [
      ...list,
      { role: 'user', content: message }
    ]);

    this.draft = '';
    this.loading.set(true);
    this.scrollBottom();

    this.activeRequest = this.support.chat(
      message,
      this.i18n.lang(),
      this.garage.car()?.carId ?? null,
      history
    ).subscribe({
      next: response => {
        if (session !== this.auth.sessionVersion()) return;
        this.messages.update(list => [
          ...list,
          {
            role: 'assistant',
            content: response.answer,
            response
          }
        ]);

        if (response.needs_manager) {
          this.managerVisible.set(true);
        }

        this.loading.set(false);
        this.scrollBottom();
      },
      error: () => {
        if (session !== this.auth.sessionVersion()) return;
        this.messages.update(list => [
          ...list,
          {
            role: 'assistant',
            content: this.tr(
              'Не удалось получить ответ. Попробуйте позже или обратитесь к менеджеру.',
              'Unable to get a response. Try again later or contact our manager.'
            )
          }
        ]);

        this.managerVisible.set(true);
        this.loading.set(false);
        this.scrollBottom();
      }
    });
  }

  rate(index: number, feedback: 'up' | 'down'): void {
    this.messages.update(list =>
      list.map((m, i) =>
        i === index ? { ...m, feedback } : m
      )
    );

    if (feedback === 'down') {
      this.showManager();
    }
  }

  showManager(): void {
    this.managerVisible.set(true);
    this.scrollBottom();
  }

  copy(text: string): void {
    navigator.clipboard?.writeText(text).catch(() => {});
  }

  onEnter(event: Event): void {
    if (!(event instanceof KeyboardEvent)) return;

    if (!event.shiftKey && !event.isComposing) {
      event.preventDefault();
      this.send();
    }
  }

  private scrollBottom(): void {
    setTimeout(() => {
      const el = this.messagesArea?.nativeElement;
      if (el) {
        el.scrollTop = this.messages().length
          ? el.scrollHeight
          : 0;
      }
    }, 80);
  }
}
