function ejemplo_11_3()
  % Ejemplo 11.3 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 462): potencia de la fuente y del resistor.
  % I = V/(4 − j2); la fuente entrega ½Re(V I*) y el resistor absorbe ½|I|²R.
  % Respuesta del libro: I = 1.118∠56.57° A, la fuente entrega 2.5 W y el resistor absorbe 2.5 W.
  V = 5 * exp(1i * deg2rad(30));   % V, pico
  R = 4; Zc = -2i;                 % Ω
  I = V / (R + Zc);
  printf('|I| = %.6g A\n', abs(I));
  printf('∠I = %.6g °\n', rad2deg(angle(I)));
  printf('P fuente, entregada = %.6g W\n', 0.5 * real(V * conj(I)));
  printf('P 4 Ω = %.6g W\n', 0.5 * abs(I)^2 * R);
end
