function problema_14_93()
  % Problema 14.93 (Alexander y Sadiku, 3.ª ed., sección 14.12): puente desfasador RC.
  % H = (1 − sRC)/(1 + sRC): numerador y denominador conjugados en s = jω, así que |H| = 1.
  x = 1;   % ωRC; el módulo es 1 para cualquier valor
  printf('H(s) = %s\n', '$\frac{1 - sRC}{1 + sRC}$');
  printf('|H| = %.6g\n', abs((1 - 1i * x) / (1 + 1i * x)));
end
