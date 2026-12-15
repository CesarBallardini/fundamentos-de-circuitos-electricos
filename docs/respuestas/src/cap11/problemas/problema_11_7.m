function problema_11_7()
  % Problema 11.7 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia del resistor de 10 Ω.
  % Nodal en c y d con 8Io = 2(Vs − 0.1Vd) saliendo de c; P = ½|Vo|²/10.
  Vs = 8 * exp(1i * deg2rad(20));     % V, pico
  ZL = 5i; ZC = 1 / (1i * 0.2);       % Ω: j5 y -j5
  % Incógnitas [Vc; Vd]; la fuente 8Io = 2(Vs - 0.1Vd) sale del nodo c.
  Y = [1 / ZL + 1 / ZC, -1 / ZC - 2 * 0.1;
       -1 / ZC,          1 / ZC + 1 / 10];
  v = Y \ [-2 * Vs; 0];
  Vd = v(2);
  printf('P 10 Ω = %.6g W\n', 0.5 * abs(Vd)^2 / 10);
end
