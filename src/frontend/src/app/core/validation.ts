export function isValidPhone(value: string): boolean {
  const phone = value.replace(/[\s()-]/g, '');

  return value.trim().length <= 20 &&
    /^(?:\+7|7|8)[0-9]{10}$/.test(phone);
}

export function isValidDeliveryAddress(value: string): boolean {
  return value.trim().length > 0 &&
    value.trim().length <= 255;
}
