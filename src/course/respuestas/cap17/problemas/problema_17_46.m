function problema_17_46()
  % Problema 17.46 (Alexander y Sadiku, 3.ª ed., sección 17.5): dos sumas de senoides de igual frecuencia.
  % Suma fasorial; sen x = cos(x - 90°).
  a = 5 - 2 * exp(-1j * 60 * pi / 180);
  b = 8 * exp(1j * (45 - 90) * pi / 180) + 10 * exp(-1j * 22.5 * pi / 180);
  texto_a = sprintf('%.4g cos(3t + %.2f°)', abs(a), angle(a) * 180 / pi);
  texto_b = sprintf('%.4g cos(πt − %.2f°)', abs(b), -angle(b) * 180 / pi);
  printf('a) 5 cos 3t − 2 cos(3t − π/3) = %s\n', texto_a);
  printf('b) 8 sen(πt + π/4) + 10 cos(πt − π/8) = %s\n', texto_b);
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
