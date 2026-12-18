function problema_17_62()
  % Problema 17.62 (Alexander y Sadiku, 3.ª ed., sección 17.6): serie a partir de espectros con fases de ±90°.
  % Respuestas en forma de expresión.

  printf('a) v(t) = %s\n', '12 + 10 cos(2ω0t + 90°) + 8 cos(4ω0t − 90°) + 5 cos(6ω0t + 90°) + 3 cos(8ω0t − 90°)');
  printf('a) en senos = %s\n', '12 − 10 sen 2ω0t + 8 sen 4ω0t − 5 sen 6ω0t + 3 sen 8ω0t');
  printf('b) = %s\n', 'ni par ni impar: la parte alterna es impar, pero la cd de 12 rompe la simetría');
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
