function problema_16_34()
  % Problema 16.34 (Alexander y Sadiku, 3.ª ed., sección 16.4): función de transferencia de un filtro RLC.
  % Divisor de tension: H = Zp/(2 + s + Zp) con Zp = 4/(1 + 0.4s), es decir 10/(s^2 + 4.5s + 15).
  printf('H(s) = %s\n', '$\frac{10}{s^{2} + 4.5s + 15}$');
end
