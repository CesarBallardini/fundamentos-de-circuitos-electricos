function ejemplo_13_17()
  % Ejemplo 13.17 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 596): un transformador de distribución para un hogar.
  % Np = Ns Vp/Vs; Ip = S/Vp.
  % Respuesta del libro: Np = 720 vueltas, Ip = 6.729 A.
  Vp = 2400; Vs = 240; Ns = 72;
  S = 8 * 100 + 350 + 15000;   % W, cargas resistivas
  printf('Np = %.6g vueltas\n', Ns * Vp / Vs);
  printf('Ip = %.6g A\n', S / Vp);
end
