function ejemplo_17_2()
  % Ejemplo 17.2 (Alexander y Sadiku, 3.ª ed., sección 17.2, p. 763): rampa de 0 a 1 y cero, T = 2 s: espectros.
  % a0 = 1/4, an = ((-1)^n - 1)/(n pi)^2, bn = (-1)^(n+1)/(n pi); fases entre 0 y 360.
  % Respuesta del libro: A1 = 0.3773, phi1 = 237.5, phi3 = 258.0, phi5 = 262.7 grados.
  n = 1:5;
  an = ((-1).^n - 1) ./ (n * pi).^2;
  bn = (-1).^(n + 1) ./ (n * pi);
  fasores = an - 1j * bn;
  printf('a0 = %s\n', texto(0.25));
  printf('a1…a5 = %s\n', texto(limpio(an)));
  printf('b1…b5 = %s\n', texto(limpio(bn)));
  printf('A1…A5 = %s\n', texto(limpio(abs(fasores))));
  printf('φ1, φ3, φ5 = %s °\n', texto(limpio(mod(angle(fasores(1:2:5)) * 180 / pi, 360))));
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
