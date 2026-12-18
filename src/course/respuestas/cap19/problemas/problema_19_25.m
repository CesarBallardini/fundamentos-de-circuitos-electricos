function problema_19_25()
  % Problema 19.25 (Alexander y Sadiku, 3.ª ed., sección 19.3): una red resistiva con parámetros y dados.
  y = [1 -0.5; -0.5 1.5];
  ya = y(1, 1) + y(1, 2); yb = -y(1, 2); yc = y(2, 2) + y(1, 2);   % derivación 1, serie, derivación 2
  printf('R derivación en el puerto 1 = %.6g Ω\n', real(1 / ya));
  printf('R en serie = %.6g Ω\n', real(1 / yb));
  printf('R derivación en el puerto 2 = %.6g Ω\n', real(1 / yc));
end
