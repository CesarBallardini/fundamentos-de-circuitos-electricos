function problema_2_2()
  % Problema 2.2 (Alexander y Sadiku, 3.ª ed., sección 2.2): resistencia de una lámpara en caliente.
  % Con los valores nominales, p = v^2/R: R = v^2/p.
  v = 120;   % V
  p = 60;    % W
  printf('R = %.6g Ω\n', v^2 / p);
end
