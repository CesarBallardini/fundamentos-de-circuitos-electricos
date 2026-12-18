function problema_2_14()
  % Problema 2.14 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK con potenciales de nodo.
  % Potenciales de nodo de la figura 2.78 por las fuentes conocidas; cada incógnita es una diferencia.
  MR = 5;         % potenciales de nodo, V
  MC = MR + 2;
  ML = -4;
  T = ML + 3;
  printf('V1 = %.6g V\n', T - MC);
  printf('V2 = %.6g V\n', MR - T);
  printf('V3 = %.6g V\n', ML - MC);
  printf('V4 = %.6g V\n', MC);
end
