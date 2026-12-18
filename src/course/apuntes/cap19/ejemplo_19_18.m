function ejemplo_19_18()
  % Ejemplo 19.18 (Alexander y Sadiku, 3.ª ed., sección 19.9, p. 887): síntesis de un Butterworth de tercer orden.
  k = fraccion_continua([1 0 2 0], [2 0 1]);   % 1/y22 = (s^3 + 2s)/(2s^2 + 1)
  printf('L3 = %.6g H\n', real(k(1)));
  printf('C2 = %.6g F\n', real(k(2)));
  printf('L1 = %.6g H\n', real(k(3)));
end

function k = fraccion_continua(a, b)
  % Los k de la fracción continua de a/b alrededor de s -> inf (primera forma de Cauer): cada cociente es k s.
  k = [];
  while any(b)
    [q, r] = deconv(a, b);
    k(end + 1) = q(1);
    r(abs(r) <= 1e-9 * max(abs(a))) = 0;
    if ~any(r)
      break;
    end
    r = r(find(r, 1):end);   % sin los ceros de adelante
    a = b;
    b = r;
  end
end
