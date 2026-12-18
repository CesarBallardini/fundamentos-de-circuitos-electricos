function problema_2_24()
  % Problema 2.24 (Alexander y Sadiku, 3.ª ed., sección 2.4): ganancia con una fuente de corriente controlada.
  % Io por la malla izquierda; Vo = -alfa Io (R3 || R4). Con R iguales, Vo/Vs = -alfa/4 (figura 2.88).
  ganancia = @(alfa, R1, R2, R3, R4) -alfa * (R3 * R4 / (R3 + R4)) / (R1 + R2);
  alfa = -10 / ganancia(1, 1, 1, 1, 1);   % la ganancia es proporcional a alfa
  printf('Vo/Vs = %s\n', '$-\dfrac{\alpha R_3 R_4}{(R_1+R_2)(R_3+R_4)}$');
  printf('α (R iguales, Vo/Vs = −10) = %.6g\n', alfa);
end
