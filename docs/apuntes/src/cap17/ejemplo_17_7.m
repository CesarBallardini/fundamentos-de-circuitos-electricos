function ejemplo_17_7()
  % Ejemplo 17.7 (Alexander y Sadiku, 3.ª ed., sección 17.4, pp. 776–777): corriente de la bobina por armónicas.
  % Vn = 2 (-1)^n (1 + j n)/(1 + n^2); nodo con 2 H y 4 ohm en paralelo; Io = Vnodo/(j 2 n).
  % Respuesta del libro: io = 1/4 + sum (-1)^n/(2 (1 + n^2)) cos nt A.
  printf('io cd = %s A\n', texto(1 / 4));   % en cd la bobina es un corto: 1 V sobre 4 ohm
  for n = 1:4
    vn = 2 * (-1)^n * (1 + 1j * n) / (1 + n^2);   % fasor de la armónica n de la fuente
    zl = 2j * n;                                 % bobina de 2 H en w = n rad/s
    zp = zl * 4 / (zl + 4);                      % en paralelo con 4 ohm
    io = vn * zp / (4 + zp) / zl;
    printf('Io%d = %s A\n', n, texto(real(io)));   % la parte imaginaria es nula
  end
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
