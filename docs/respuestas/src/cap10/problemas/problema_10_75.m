function problema_10_75()
  % Problema 10.75 (Alexander y Sadiku, 3.ª ed., sección 10.7): pasaaltos de Sallen-Key de ganancia 3.
  % Incógnitas [VM; VP] con Vs = 1 V y Vo = 3 VP.
  w = 2000;                                   % rad/s
  R1 = 100e3; R2 = 100e3;
  YC1 = 1i*w*1e-9; YC2 = YC1;
  A = [YC2,                 -(YC2 + 1/R2);    % nodo P
       YC1 + YC2 + 1/R1,    -YC2 - 3/R1];     % nodo M (Vo = 3 VP)
  x = A \ [0; YC1*1];                         % con Vs = 1 V
  g = 3 * x(2);
  desfase = angle(g) * 180 / pi;
  if desfase <= -180 + 1e-9                   % el ángulo en (-180°, 180°]
    desfase = 180;
  end
  printf('ganancia |Vo/Vs| = %.6g\n', abs(g));
  printf('desfase = %.6g °\n', desfase);
end
