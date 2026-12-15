function problema_17_44()
  % Problema 17.44 (Alexander y Sadiku, 3.ª ed., sección 17.5): potencia de un elemento con armónicas 1, 2 y 3.
  % Pn = Vn In cos(theta_n - phi_n)/2 para cada armónica.
  Vm = [30 10 4];   Vf = [25 35 -10];   % amplitud [V] y fase [°] en w = 1, 2 y 3 rad/s
  Im = [2 1 0];     If = [0 -10 0];     % la corriente no tiene tercera armónica
  p = 0.5 * Vm .* Im .* cos((Vf - If) * pi / 180);
  printf('a) P = %s W\n', texto(sum(p)));
  printf('b) P1, P2, P3 = %s W\n', texto(p));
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
