function problema_de_practica_1_5()
  % Problema de práctica 1.5 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 13): la corriente del ejemplo 1.5 con otras leyes.
  % p = v i en t = 5 ms, con i = 5 cos 60πt A y a) v = 2i, b) v = 10 + 5 ∫ i dt (de 0 a t).
  % Respuesta del libro: a) 17.27 W, b) 29.7 W.
  t = 5e-3;                            % s
  w = 60 * pi;                         % rad/s
  corriente = @(x) 5 * cos(w * x);     % A
  i = corriente(t);
  v_a = 2 * i;                         % a) v = 2i
  v_b = 10 + 5 * integral(corriente, 0, t);   % b) v = 10 + 5 ∫ i dt
  printf('a) p = %.6g W\n', v_a * i);
  printf('b) v = %.6g V\n', v_b);
  printf('b) p = %.6g W\n', v_b * i);
end
