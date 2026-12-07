function varargout = practica_10_3()
  % Problema de practica 10.3 (Alexander y Sadiku, 3.a ed., seccion 10.3): analisis de lazo en ca (figura 10.8).
  % Planteo: Z I = V; la fuente de 2 A empuja contra el lazo 3: I3 = -2. Io = -I1.
  % Respuesta del libro: Io = 1.194 /65.45 grados A.
  E = 10*exp(1j*30*pi/180);
  Z = [8 + 2j, -4j,     0;    % lazo 1
       -4j,     6 + 4j, -6;   % lazo 2
       0,       0,      1];   % lazo 3: I3 = -2
  V = [0; -E; -2];
  I = Z \ V;
  I1 = I(1); I2 = I(2); I3 = I(3);
  vM = 4j*(I1 - I2);
  S = [8*abs(I1)^2, -2j*abs(I1)^2, 4j*abs(I1 - I2)^2, 6*abs(I2 - I3)^2, E*conj(I2), (E - vM)*conj(2)] / 2;
  r = struct('Z', Z, 'V', V, 'I', I, 'Io', -I1, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Io = %.4f /%.2f grados A\n', abs(r.Io), angle(r.Io)*180/pi);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = practica_10_3();
%! assert(abs(r.Io), 1.194, 5e-4);
%! assert(angle(r.Io)*180/pi, 65.45, 0.01);
%! assert(abs(r.sumaS), 0, 1e-9);
