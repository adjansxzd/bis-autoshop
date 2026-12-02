import { TestBed } from '@angular/core/testing';
import { signal } from '@angular/core';
import { provideHttpClient } from '@angular/common/http';

import { CartService } from './cart.service';
import { AuthService } from './auth.service';
import { I18nService } from './i18n.service';
import { Product } from './models';

describe('CartService - Guest cart and stock', () => {
  let service: CartService;
  let previousCart: string | null;

  function product(stock = 5): Product {
    return {
      id: 1,
      sku: 'TEST-001',
      name_en: 'Test brake pad',
      name_ru: 'Тестовая колодка',
      price: '5000',
      stock,
      in_stock: stock > 0,
    } as Product;
  }

  beforeEach(() => {
    previousCart = localStorage.getItem('guest_cart');
    localStorage.removeItem('guest_cart');

    TestBed.configureTestingModule({
      providers: [
        provideHttpClient(),
        {
          provide: AuthService,
          useValue: {
            isLoggedIn: signal(false),
          },
        },
        {
          provide: I18nService,
          useValue: {
            t: () => 'Only {n} in stock.',
          },
        },
      ],
    });

    service = TestBed.inject(CartService);
    service.load();
  });

  afterEach(() => {
    TestBed.resetTestingModule();

    if (previousCart === null) {
      localStorage.removeItem('guest_cart');
    } else {
      localStorage.setItem('guest_cart', previousCart);
    }
  });

  it('11 - adds a product to the cart', () => {
    service.add(product()).subscribe();

    expect(service.count()).toBe(1);
    expect(service.inCart(1)).toBe(1);
  });

  it('12 - calculates the correct cart total', () => {
    service.add(product(), 2).subscribe();

    expect(Number(service.cart()?.total)).toBe(10000);
  });

  it('13 - removes a product from the cart', () => {
    service.add(product()).subscribe();
    service.remove(-1).subscribe();

    expect(service.count()).toBe(0);
    expect(service.cart()?.items.length).toBe(0);
  });

  it('14 - allows adding the last available item', () => {
    service.add(product(1)).subscribe();

    expect(service.inCart(1)).toBe(1);
  });

  it('15 - prevents exceeding available stock', () => {
    const onError = jasmine.createSpy('onError');

    service.add(product(1)).subscribe();
    service.add(product(1)).subscribe({
      error: onError,
    });

    expect(onError).toHaveBeenCalled();
    expect(service.inCart(1)).toBe(1);
  });

  it('16 - rejects an out-of-stock product', () => {
    const onError = jasmine.createSpy('onError');

    service.add(product(0)).subscribe({
      error: onError,
    });

    expect(onError).toHaveBeenCalled();
    expect(service.count()).toBe(0);
  });
});
