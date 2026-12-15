function problema_4_85()
  % Problema 4.85 (Alexander y Sadiku, 3.ª ed., sección 4.10): red lineal medida con dos cargas.
  % VTh - (v/R) RTh = v en cada medición: sistema 2x2; luego divisor de tensión con 20 kohm.
  A = [1, -6 / 10e3;     % VTh - (v/R) RTh = v, con 10 kohm
       1, -12 / 30e3];   % y con 30 kohm
  x = A \ [6; 12];
  vth = x(1); rth = x(2);
  printf('a) VTh = %.6g V\n', vth);
  printf('a) RTh = %.6g kΩ\n', rth / 1e3);
  printf('b) Vab con 20 kΩ = %.6g V\n', vth * 20e3 / (20e3 + rth));
end
