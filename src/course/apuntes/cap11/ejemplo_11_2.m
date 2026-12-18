function ejemplo_11_2()
  % Ejemplo 11.2 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 461): potencia promedio en una impedancia.
  % I = V/Z; P = ½Re(V I*), igual a ½|I|²R.
  % Respuesta del libro: I = 1.576∠66.8° A, P = 37.24 W.
  V = 120;           % V, pico, ángulo 0°
  Z = 30 - 70i;      % Ω
  I = V / Z;
  P = 0.5 * real(V * conj(I));   % igual a 0.5 * abs(I)^2 * real(Z)
  printf('|I| = %.6g A\n', abs(I));
  printf('∠I = %.6g °\n', rad2deg(angle(I)));
  printf('P = %.6g W\n', P);
end
