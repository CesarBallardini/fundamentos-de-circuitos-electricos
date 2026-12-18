function problema_11_8()
  % Problema 11.8 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia del resistor de 40 Ω.
  % LCK en a: 6 = Va/j10 + Io; en b: 1.5 Io = Vb/40, con Io = (Va − Vb)/(−j20).
  ZL = 10i; ZC = 1 / (1i * 0.05);     % Ω: j10 y -j20
  Y = [1 / ZL + 1 / ZC, -1 / ZC;
       -1.5 / ZC,        1.5 / ZC + 1 / 40];
  v = Y \ [6; 0];
  Vb = v(2);
  printf('P 40 Ω = %.6g W\n', 0.5 * abs(Vb)^2 / 40);
end
