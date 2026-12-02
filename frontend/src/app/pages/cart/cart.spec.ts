import { TestBed } from '@angular/core/testing';
import { signal } from '@angular/core';
import { Router } from '@angular/router';
import { of } from 'rxjs';

import { CartPage } from './cart';
import { CartService } from '../../core/cart.service';
import { AuthService } from '../../core/auth.service';
import { GarageService } from '../../core/garage.service';
import { Cart } from '../../core/models';

describe('CartPage', () => {
  let component: CartPage;
  let cartState: ReturnType<typeof signal<Cart | null>>;

  beforeEach(() => {
    cartState = signal<Cart | null>({
      id: 1,
      items: [],
      total: '10000',
    });

    TestBed.configureTestingModule({
      providers: [
        {
          provide: CartService,
          useValue: {
            cart: cartState,
            deliveryOptions: () => of({
              courier_price: '1500',
              free_from: '50000',
              pickup_address: 'Almaty',
            }),
          },
        },
        {
          provide: AuthService,
          useValue: { user: signal(null) },
        },
        {
          provide: GarageService,
          useValue: { car: signal(null) },
        },
        {
          provide: Router,
          useValue: { navigate: jasmine.createSpy('navigate') },
        },
      ],
    });

    component = TestBed.runInInjectionContext(
      () => new CartPage()
    );

    component.ngOnInit();
  });

  it('01 - accepts a valid phone number', () => {
    component.phone = '+77001234567';
    expect(component.isPhoneValid()).toBeTrue();
  });

  it('02 - accepts a formatted phone number', () => {
    component.phone = '+7 (700) 123-45-67';
    expect(component.isPhoneValid()).toBeTrue();
  });

  it('03 - rejects a short phone number', () => {
    component.phone = '12345';
    expect(component.isPhoneValid()).toBeFalse();
  });

  it('04 - rejects letters in a phone number', () => {
    component.phone = '+7700ABC4567';
    expect(component.isPhoneValid()).toBeFalse();
  });

  it('05 - rejects an empty phone number', () => {
    component.phone = '';
    expect(component.isPhoneValid()).toBeFalse();
  });

  it('06 - rejects an empty courier address', () => {
    component.delivery.set('courier');
    component.address = '';
    expect(component.isAddressValid()).toBeFalse();
  });

  it('07 - accepts a complete delivery address', () => {
    component.delivery.set('courier');
    component.address = 'Almaty, Abay 128';
    expect(component.isAddressValid()).toBeTrue();
  });

  it('08 - allows pickup without an address', () => {
    component.delivery.set('pickup');
    component.address = '';
    expect(component.isAddressValid()).toBeTrue();
  });

  it('09 - calculates standard courier delivery cost', () => {
    component.delivery.set('courier');
    expect(component.deliveryCost()).toBe(1500);
  });

  it('10 - provides free delivery from 50000 KZT', () => {
    component.delivery.set('courier');
    cartState.set({
      id: 1,
      items: [],
      total: '50000',
    });

    expect(component.deliveryCost()).toBe(0);
  });
});
