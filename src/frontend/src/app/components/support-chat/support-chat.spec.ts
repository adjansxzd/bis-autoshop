import {
  ComponentFixture,
  TestBed,
  fakeAsync,
  tick
} from '@angular/core/testing';

import { signal } from '@angular/core';
import { Subject, of, throwError } from 'rxjs';

import { SupportChat } from './support-chat';
import {
  SupportService,
  SupportResponse
} from '../../core/support.service';

import { AuthService } from '../../core/auth.service';
import { I18nService } from '../../core/i18n.service';
import { GarageService } from '../../core/garage.service';

describe('AutoShop AI - SupportChat', () => {
  let fixture: ComponentFixture<SupportChat>;
  let component: SupportChat;
  let support: jasmine.SpyObj<SupportService>;
  let sessionVersion: ReturnType<typeof signal<number>>;

  const response: SupportResponse = {
    answer: 'Matching products found.',
    products: [],
    needs_manager: false,
    mode: 'ai',
    manager: {
      phone: '+7 000 000 00 00',
      hours: 'Mon-Sat 09:00-20:00',
      available_channel: 'phone'
    }
  };

  beforeEach(async () => {
    sessionVersion = signal(0);

    support = jasmine.createSpyObj(
      'SupportService',
      ['chat']
    );

    support.chat.and.returnValue(of(response));

    await TestBed.configureTestingModule({
      imports: [SupportChat],
      providers: [
        {
          provide: SupportService,
          useValue: support
        },
        {
          provide: AuthService,
          useValue: { sessionVersion }
        },
        {
          provide: I18nService,
          useValue: { lang: signal('en') }
        },
        {
          provide: GarageService,
          useValue: {
            car: signal({
              carId: 16,
              make: 'Kia',
              model: 'K5',
              year: 2023
            }),
            label: signal('2023 Kia K5')
          }
        }
      ]
    })
    .overrideComponent(SupportChat, {
      set: { template: '' }
    })
    .compileComponents();

    fixture = TestBed.createComponent(SupportChat);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('01 - opens and closes the chat', fakeAsync(() => {
    expect(component.opened()).toBeFalse();

    component.toggle();
    expect(component.opened()).toBeTrue();

    component.toggle();
    expect(component.opened()).toBeFalse();

    tick(100);
  }));

  it('02 - sends a valid message with selected car', fakeAsync(() => {
    component.send('  Find Baseus products  ');

    expect(support.chat).toHaveBeenCalledWith(
      'Find Baseus products',
      'en',
      16,
      []
    );

    expect(component.messages()[0].content)
      .toBe('Find Baseus products');

    expect(component.draft).toBe('');

    tick(100);
  }));

  it('03 - rejects empty messages', () => {
    component.send('');
    component.send('   ');

    expect(support.chat).not.toHaveBeenCalled();
    expect(component.messages().length).toBe(0);
  });

  it('04 - rejects messages longer than 2000 characters', () => {
    component.send('x'.repeat(2001));

    expect(support.chat).not.toHaveBeenCalled();
    expect(component.messages().length).toBe(0);
  });

  it('05 - prevents duplicate requests while loading', fakeAsync(() => {
    const pending = new Subject<SupportResponse>();

    support.chat.and.returnValue(pending);

    component.send('First message');

    expect(component.loading()).toBeTrue();

    component.send('Second message');

    expect(support.chat).toHaveBeenCalledTimes(1);
    expect(component.messages().length).toBe(1);

    pending.next(response);
    pending.complete();

    expect(component.loading()).toBeFalse();

    tick(100);
  }));

  it('06 - stores the AI response correctly', fakeAsync(() => {
    component.send('Find products');

    const messages = component.messages();

    expect(messages.length).toBe(2);
    expect(messages[1].role).toBe('assistant');
    expect(messages[1].content).toBe(response.answer);
    expect(messages[1].response).toEqual(response);
    expect(component.loading()).toBeFalse();

    tick(100);
  }));

  it('07 - handles API errors and offers manager support', fakeAsync(() => {
    support.chat.and.returnValue(
      throwError(() => new Error('Simulated API error'))
    );

    component.send('Find products');

    expect(component.managerVisible()).toBeTrue();
    expect(component.loading()).toBeFalse();

    expect(component.messages()[1].content)
      .toContain('Unable to get a response');

    tick(100);
  }));

  it('08 - clears history when starting a new chat', fakeAsync(() => {
    component.send('Find products');
    component.showManager();
    component.draft = 'Unsent message';

    component.newChat();

    expect(component.messages().length).toBe(0);
    expect(component.managerVisible()).toBeFalse();
    expect(component.draft).toBe('');

    tick(100);
  }));

  it('09 - clears private history after session change', fakeAsync(() => {
    component.send('Previous customer message');
    component.showManager();
    component.draft = 'Private draft';

    sessionVersion.update(v => v + 1);
    fixture.detectChanges();

    expect(component.messages().length).toBe(0);
    expect(component.managerVisible()).toBeFalse();
    expect(component.loading()).toBeFalse();
    expect(component.draft).toBe('');

    tick(100);
  }));

  it('10 - cancels requests from the previous session', fakeAsync(() => {
    const pending = new Subject<SupportResponse>();

    support.chat.and.returnValue(pending);

    component.send('Previous session request');

    expect(component.loading()).toBeTrue();
    expect(pending.observed).toBeTrue();

    sessionVersion.update(v => v + 1);
    fixture.detectChanges();

    expect(pending.observed).toBeFalse();
    expect(component.loading()).toBeFalse();

    pending.next(response);
    pending.complete();

    expect(component.messages().length).toBe(0);

    tick(100);
  }));
});
