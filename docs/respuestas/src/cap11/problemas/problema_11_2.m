function problema_11_2()
  % Problema 11.2 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia promedio de cada elemento.
  % Vb = Is·[5 || (j1 − j4)]; P = ½Re(V I*) de cada elemento.
  Is = 2;                                % A, pico
  R = 5; ZL = 1i; ZC = 1 / (1i * 0.25);  % Ω: 5, j1 y -j4
  Z_rama = ZL + ZC;                      % inductor y capacitor en serie
  Vb = Is * R * Z_rama / (R + Z_rama);
  I_rama = Vb / Z_rama;
  printf('P fuente, entregada = %.6g W\n', 0.5 * real(Vb * Is));
  printf('P 5 Ω = %.6g W\n', 0.5 * abs(Vb)^2 / R);
  printf('P inductor = %.6g W\n', 0.5 * abs(I_rama)^2 * real(ZL));
  printf('P capacitor = %.6g W\n', 0.5 * abs(I_rama)^2 * real(ZC));
end
