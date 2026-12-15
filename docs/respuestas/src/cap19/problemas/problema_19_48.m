function problema_19_48()
  % Problema 19.48 (Alexander y Sadiku, 3.ª ed., sección 19.5): impedancia de entrada desde los parámetros T.
  A = 4; B = 30; C = 0.1; D = 1.5;
  printf('a) Zent = %.6g Ω\n', real(B / D));
  printf('b) Zent = %.6g Ω\n', real(A / C));
end
